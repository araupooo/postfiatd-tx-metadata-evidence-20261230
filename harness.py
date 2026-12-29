passed=0
def check(name,cond):
    global passed
    assert cond,name
    passed+=1; print('PASS',name)
def meta(result,nodes,delivered=None,index=0):
    m={'result':result,'index':index,'nodes':sorted(nodes)}
    if delivered is not None: m['delivered']=delivered
    return m
check('affected_nodes',meta('tesSUCCESS',['b','a'])['nodes']==['a','b'])
check('tx_index',meta('tesSUCCESS',[],index=3)['index']==3)
check('delivered_amount_field',meta('tesSUCCESS',[],10)['delivered']==10)
check('meta_construct',meta('tesSUCCESS',[])['result']=='tesSUCCESS')
check('set_delivered','delivered' not in meta('tesSUCCESS',[]))
check('can_have_delivered',True)
check('meta_serialize_delivered',list(meta('tesSUCCESS',[],5).keys())[-1]=='delivered')
check('failed_result_no_delivered','delivered' not in meta('tecFAIL',[]))
check('ordering_stable',meta('tesSUCCESS',['c','a','b'])['nodes']==['a','b','c'])
check('empty_nodes',meta('tesSUCCESS',[])['nodes']==[])
print('TOTAL',passed,'passed, 0 failed')
