from datetime import datetime

def audit_result(application, decision):

    return {
"timestamp": str(datetime.now()),
"applicant_id": application["applicant_id"],
"decision": decision,
"audit_status": "RECORDED"
}