#!/usr/bin/env python3
"""Attach metadata-only access logging after deploying the observability stack."""
import argparse,subprocess,json,tempfile,os
p=argparse.ArgumentParser();p.add_argument('--api-id',required=True);p.add_argument('--stack',default='aurel-observability');a=p.parse_args()
r=subprocess.run(['aws','cloudformation','describe-stacks','--stack-name',a.stack,'--output','json'],check=True,capture_output=True,text=True)
out={x['OutputKey']:x['OutputValue']for x in json.loads(r.stdout)['Stacks'][0]['Outputs']}
arn=out['AccessLogArn'].removesuffix(':*')
fmt=json.dumps({'requestId':'$context.requestId','requestTime':'$context.requestTimeEpoch','routeKey':'$context.routeKey','status':'$context.status','responseLength':'$context.responseLength','integrationLatency':'$context.integrationLatency'})
fd,name=tempfile.mkstemp(suffix='.json')
try:
 with os.fdopen(fd,'w')as f:json.dump({'DestinationArn':arn,'Format':fmt},f)
 subprocess.run(['aws','apigatewayv2','update-stage','--api-id',a.api_id,'--stage-name','$default','--access-log-settings','file://'+name],check=True,stdout=subprocess.DEVNULL)
finally:os.unlink(name)
print('Metadata-only API access logs configured. Reapply after backend stage changes.')
