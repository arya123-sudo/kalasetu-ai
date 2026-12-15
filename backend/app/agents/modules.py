from ..schemas import *
def saathi(i:SaathiInput):
    w=[] if i.text.strip() else ["empty onboarding text"]
    return AgentResult(agent="Saathi Onboarding",status="ok" if not w else "needs_input",output={"language":i.language,"transcript":i.text},warnings=w)
def profile(i:ProfileInput):
    missing=[f for f,v in [("name",i.name),("art_forms",i.art_forms),("fee",i.fee),("location",i.location)] if not v]
    return AgentResult(agent="Profile Intelligence",status="ok" if not missing else "incomplete",output={"completeness":round((4-len(missing))/4*100),"missing":missing,"verification":"self-declared"},warnings=[f"missing {m}" for m in missing])
def event(i:EventInput):
    w=[] if i.art_form else ["art_form missing"]
    return AgentResult(agent="Event Intelligence",status="ok" if not w else "incomplete",output=i.model_dump(),warnings=w)
def matching(i:MatchingInput):
    scored=[]
    for a in i.artists:
        s=0
        if a.get("art_form")==i.event.art_form: s+=30
        if a.get("specialisation"): s+=15
        if a.get("group_size",0)>=i.event.artists_needed: s+=10
        if a.get("available",True): s+=10
        if a.get("location")==i.event.location: s+=10
        if i.event.budget and a.get("fee",10**9)<=i.event.budget: s+=10
        if i.event.language in a.get("languages",[]): s+=10
        s+=min(5,a.get("rating_points",0))
        scored.append({"name":a.get("name"),"score":s})
    scored.sort(key=lambda x:-x["score"])
    return AgentResult(agent="Artist Matching",output={"ranked":scored,"weights":"30/15/10/10/10/10/10/5"})
def quotation(i:QuotationInput):
    fee=i.counter_offer or i.artist_fee; platform=round(fee*0.05); total=fee+platform
    return AgentResult(agent="Quotation & Agreement",output={"artist_fee":fee,"platform_fee":platform,"total":total,"advance":total//2,"balance":total-total//2,"payment":"simulated"})
def execution(i:ExecutionInput):
    return AgentResult(agent="Execution & Impact",output={"stage":i.stage,"advance_paid":i.advance_paid,"performed":i.performed,"payment_claim":"simulated only"})
