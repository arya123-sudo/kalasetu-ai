from app.schemas import *
from app.agents.modules import *
def test_saathi(): assert saathi(SaathiInput(text="hello")).status=="ok"
def test_profile_missing(): assert profile(ProfileInput()).status=="incomplete"
def test_event(): assert event(EventInput(art_form="Dollu Kunitha")).status=="ok"
def test_matching():
    r=matching(MatchingInput(event=EventInput(art_form="Dollu Kunitha",location="Mysuru",budget=30000,artists_needed=8),artists=[{"name":"Namma Nada","art_form":"Dollu Kunitha","specialisation":True,"group_size":10,"location":"Mysuru","fee":25000,"languages":["Kannada"],"rating_points":5}]))
    assert r.output["ranked"][0]["score"]==100
def test_quotation():
    r=quotation(QuotationInput(artist_fee=25000)); assert r.output=={"artist_fee":25000,"platform_fee":1250,"total":26250,"advance":13125,"balance":13125,"payment":"simulated"}
def test_counter(): assert quotation(QuotationInput(artist_fee=25000,counter_offer=23000)).output["total"]==24150
def test_execution(): assert execution(ExecutionInput()).output["payment_claim"]=="simulated only"
def test_invalid_fee():
    try: QuotationInput(artist_fee=0); assert False
    except Exception: assert True
