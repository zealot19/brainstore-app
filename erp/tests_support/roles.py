"""Explicit least-privilege actors for boundary tests; no production bypasses."""
from apps.iam.models import User,Profile,ProfileModule,ProfileFunction,ProfilePrivilege,PrivilegeCatalog


def user_with_rights(company,username,branch,codes):
    user=User.objects.create(company=company,username=username,last_name=username,default_branch=branch)
    user.branches.add(branch)
    profile=Profile.objects.create(company=company,name=username.upper())
    for code in codes:
        module,function,verb=code.split('.')
        privilege=PrivilegeCatalog.objects.get(function__module_code=module,function__code=function,code=verb)
        ProfileModule.objects.get_or_create(profile=profile,module_code=module)
        ProfileFunction.objects.get_or_create(profile=profile,function=privilege.function)
        ProfilePrivilege.objects.get_or_create(profile=profile,privilege=privilege)
    user.profiles.add(profile)
    return user
