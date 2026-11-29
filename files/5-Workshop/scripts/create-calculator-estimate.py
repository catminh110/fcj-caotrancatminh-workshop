#!/usr/bin/env python3
"""Create a free AWS Pricing Calculator workload estimate from explicit scenario inputs."""
import subprocess,json,uuid,tempfile,os,argparse
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--inputs',default='aws-calculator-inputs.json');a=p.parse_args()
def aws(service,operation,payload=None):
 args=['aws',service,operation,'--region','us-east-1','--output','json'];name=None
 try:
  if payload is not None:
   fd,name=tempfile.mkstemp(suffix='.json')
   with os.fdopen(fd,'w')as f:json.dump(payload,f)
   args+=['--cli-input-json','file://'+name]
  r=subprocess.run(args,check=True,capture_output=True,text=True);return json.loads(r.stdout)
 finally:
  if name:os.unlink(name)
account=aws('sts','get-caller-identity')['Account']
estimate=aws('bcm-pricing-calculator','create-workload-estimate',{'name':'AUREL-FCAJ-'+uuid.uuid4().hex[:8],'rateType':'BEFORE_DISCOUNTS','clientToken':str(uuid.uuid4())})
usage=json.loads(Path(a.inputs).read_text())
for x in usage:x['usageAccountId']=account
result=aws('bcm-pricing-calculator','batch-create-workload-estimate-usage',{'workloadEstimateId':estimate['id'],'usage':usage,'clientToken':str(uuid.uuid4())})
if result.get('errors'):raise SystemExit(json.dumps(result['errors']))
summary=aws('bcm-pricing-calculator','get-workload-estimate',{'identifier':estimate['id']})
Path('aws-calculator-estimate.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
