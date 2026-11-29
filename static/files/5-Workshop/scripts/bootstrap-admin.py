#!/usr/bin/env python3
"""Provision one Cognito admin without exposing passwords in shell arguments."""
import argparse,subprocess,json,tempfile,os,getpass
p=argparse.ArgumentParser();p.add_argument('--pool',required=True);p.add_argument('--email',required=True);a=p.parse_args()
def run(operation,payload):
 fd,name=tempfile.mkstemp(prefix='aurel-admin-',suffix='.json')
 try:
  os.fchmod(fd,0o600)
  with os.fdopen(fd,'w') as f:json.dump(payload,f)
  r=subprocess.run(['aws','cognito-idp',operation,'--cli-input-json','file://'+name],stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,text=True)
  if r.returncode:raise SystemExit('Cognito operation failed: '+r.stderr[:300])
 finally:os.unlink(name)
password=getpass.getpass('Permanent admin password (14+ characters, mixed case, digits, symbols): ')
if len(password)<14:raise SystemExit('Password must have at least 14 characters.')
run('admin-create-user',{'UserPoolId':a.pool,'Username':a.email,'UserAttributes':[{'Name':'email','Value':a.email},{'Name':'email_verified','Value':'true'}],'MessageAction':'SUPPRESS'})
run('admin-add-user-to-group',{'UserPoolId':a.pool,'Username':a.email,'GroupName':'admin'})
run('admin-set-user-password',{'UserPoolId':a.pool,'Username':a.email,'Password':password,'Permanent':True})
print('Admin provisioned. No invitation was sent. Keep the password private.')
