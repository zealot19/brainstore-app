"""Jeu d'essai G-Booking pour les tests : réseau BTA → ABG → YDE, un plan de 20 places,
un véhicule partenaire, un guichet avec l'administrateur pour gestionnaire."""
from datetime import timedelta

from django.core.management import call_command
from django.utils import timezone

from apps.core.models import Branch
from apps.iam.models import User


def setup_booking(company, *, open_session=True, days=1):
    from apps.fleet.models import CrewMember, Partner, Vehicle
    from apps.transport.models import Fare, FareClass, ParcelType, Route, RouteStop, SeatMap, Station
    from apps.transport.services import default_layout
    from apps.treasury.models import Treasury
    from apps.treasury.services import open_cash_session
    from apps.trips.models import Trip
    from apps.trips.services import default_arrival, save_trip
    call_command("enable_booking", verbosity=0)
    admin = User.objects.get(company=company, username="admin")
    branch = Branch.objects.filter(company=company).first()
    st = {c: Station.objects.create(company=company, branch=branch, code=c, label=l)
          for c, l in [("BTA", "Bertoua"), ("ABG", "Abong-Mbang"), ("YDE", "Yaoundé")]}
    sm = SeatMap(company=company, code="B20", label="Bus 20 places", layout=default_layout(20))
    sm.normalize()
    sm.save()
    cls = FareClass.objects.get(company=company, code="CLASS")
    route = Route.objects.create(company=company, code="BTA-YDE", label="Bertoua → Yaoundé", distance_km=345,
                                 from_station=st["BTA"], to_station=st["YDE"])
    RouteStop.objects.create(route=route, station=st["ABG"], position=1)
    Fare.objects.create(company=company, route=route, from_station=st["BTA"], to_station=st["YDE"], fare_class=cls, price=6000)
    Fare.objects.create(company=company, route=route, from_station=st["BTA"], to_station=st["YDE"], fare_class=cls,
                        trip_type="RETURN", price=11000)
    Fare.objects.create(company=company, route=route, from_station=st["BTA"], to_station=st["ABG"], fare_class=cls, price=3000)
    ParcelType.objects.create(company=company, code="STD", label="Standard", applies_to="ALL", min_price=500, max_price=50000,
                              is_default=True)
    own = Partner.objects.create(company=company, code="SOC", label="Flotte propre", is_own_fleet=True)
    ext = Partner.objects.create(company=company, code="PART1", label="Transports Ndjock", retention_rate=15)
    bus = Vehicle.objects.create(company=company, plate="LT 123 AA", name="Bus 1", partner=ext, seat_map=sm)
    bus2 = Vehicle.objects.create(company=company, plate="CE 456 BB", name="Bus 2", partner=own, seat_map=sm)
    desk = Treasury.objects.create(company=company, branch=branch, code="G01", label="Guichet 1", nature="COUNTER")
    desk.managers.add(admin)
    main = Treasury.objects.create(company=company, branch=branch, code="CC", label="Caisse centrale", nature="MAIN",
                                   is_main=True)
    session = open_cash_session(desk, admin, 0) if open_session else None
    dep = (timezone.localtime() + timedelta(days=days)).replace(hour=7, minute=0, second=0, microsecond=0)
    trip = Trip(company=company, route=route, fare_class=cls, seat_map=sm, vehicle=bus, departs_at=dep,
                arrives_at=default_arrival(route, dep), reservations_allowed=3)
    driver = CrewMember.objects.create(company=company, name="MBARGA JEAN", role="DRIVER", phone="677000001",
                                       licence_number="CE-123456")
    trip = save_trip(trip, True, admin, crew=[driver], branch=branch)
    return {"driver": driver, "admin": admin, "branch": branch, "stations": st, "seat_map": sm, "cls": cls, "route": route, "own": own,
            "partner": ext, "bus": bus, "bus2": bus2, "desk": desk, "main": main, "session": session, "trip": trip}
