import re

with open('src/App.tsx', 'r') as f:
    app = f.read()

# 1. Update activityData to include AH
new_activity_data = '''const activityData = [
  { time:'00:00', ike:32, esp:152, ah:0, normal:100 }, { time:'02:00', ike:24, esp:125, ah:2, normal:82 },
  { time:'04:00', ike:45, esp:176, ah:0, normal:91 }, { time:'06:00', ike:34, esp:208, ah:0, normal:138 },
  { time:'08:00', ike:68, esp:256, ah:8, normal:208 }, { time:'10:00', ike:54, esp:220, ah:12, normal:174 },
  { time:'12:00', ike:86, esp:312, ah:5, normal:246 }, { time:'14:00', ike:48, esp:270, ah:0, normal:222 },
  { time:'16:00', ike:66, esp:298, ah:0, normal:194 }, { time:'18:00', ike:43, esp:238, ah:0, normal:168 },
  { time:'20:00', ike:58, esp:282, ah:0, normal:205 }, { time:'22:00', ike:38, esp:196, ah:0, normal:147 },
];'''
app = re.sub(r'const activityData = \[[^;]+\];', new_activity_data, app)

# 2. Update activityChart and Overview
# We can find the start of activityChart and the end of Overview.
# They are sequential functions.
old_func_pattern = r'  function activityChart\(\) \{.*?  \}\n  function donut.*?  \}\n\n  function Overview\(\) \{.*?      <div style=\{\{height:14\}\}/>.*?      </Panel></>;\n  \}'

new_funcs = '''  function activityChart() {
    return <div className="chart-box"><ResponsiveContainer width="100%" height="100%"><AreaChart data={activityData} margin={{top:8,right:8,left:-20,bottom:0}}><defs><linearGradient id="gIke" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="var(--c-36c5f0)" stopOpacity={.18}/><stop offset="100%" stopColor="var(--c-36c5f0)" stopOpacity={0}/></linearGradient><linearGradient id="gEsp" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="var(--c-4f7cff)" stopOpacity={.16}/><stop offset="100%" stopColor="var(--c-4f7cff)" stopOpacity={0}/></linearGradient><linearGradient id="gAh" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="var(--c-fdb022)" stopOpacity={.16}/><stop offset="100%" stopColor="var(--c-fdb022)" stopOpacity={0}/></linearGradient></defs><CartesianGrid stroke="var(--rgba-148-163-184-_12)" strokeDasharray="3 5" vertical={false}/><XAxis dataKey="time" tick={{fill:'var(--c-667085)',fontSize:9}} axisLine={{stroke:'var(--rgba-148-163-184-_18)'}} tickLine={false}/><YAxis tick={{fill:'var(--c-667085)',fontSize:9}} axisLine={false} tickLine={false}/><Tooltip contentStyle={{background:'var(--c-111824)',border:'1px solid var(--rgba-148-163-184-_16)',borderRadius:8,color:'var(--c-e4e9f1)',fontSize:10}}/><Area type="monotone" dataKey="ike" stroke="var(--c-36c5f0)" fill="url(#gIke)" strokeWidth={1.8} name="IKE packets"/><Area type="monotone" dataKey="esp" stroke="var(--c-4f7cff)" fill="url(#gEsp)" strokeWidth={1.8} name="ESP packets"/><Area type="monotone" dataKey="ah" stroke="var(--c-fdb022)" fill="url(#gAh)" strokeWidth={1.8} name="AH packets"/><Area type="monotone" dataKey="normal" stroke="var(--c-8566ff)" fill="none" strokeWidth={1.5} name="Normal traffic"/></AreaChart></ResponsiveContainer></div>;
  }
  function donut(data:any[],centerText?:string) { return <div style={{width:156,height:150,position:'relative',flexShrink:0}}><ResponsiveContainer width="100%" height="100%"><PieChart><Pie data={data} dataKey="value" nameKey="name" innerRadius={52} outerRadius={66} paddingAngle={3} stroke="none">{data.map((entry:any,index:number)=><Cell key={index} fill={entry.color}/>)}</Pie><Tooltip contentStyle={{background:'var(--c-111824)',border:'1px solid var(--rgba-148-163-184-_16)',borderRadius:8,color:'var(--c-e4e9f1)',fontSize:10}}/></PieChart></ResponsiveContainer><div style={{position:'absolute',inset:0,display:'grid',placeContent:'center',textAlign:'center',pointerEvents:'none'}}><strong style={{fontSize:19,color:'var(--c-f7f9fc)'}}>{centerText||data.reduce((a:any,b:any)=>a+b.value,0)}</strong><span style={{fontSize:9,color:'var(--c-667085)'}}>events</span></div></div>; }

  function Overview() {
    const scores: [string, number][]=[['Cryptography',91],['Configuration',78],['SA Parameters',94],['Key Lifetime',89],['Replay Protection',96],['Forward Secrecy',45],['Metadata Exposure',66]];
    return <><PageHead title="Security Overview" subtitle="Real-time visibility into IPsec VPN security posture, protocol behavior and encrypted traffic intelligence." actions={<><button className="btn" onClick={()=>navigate('testbed')}><Zap size={14}/>VPN Testbed</button><button className="btn" onClick={()=>navigate('threats')}><Target size={14}/>Threat Matrix</button><button className="btn" onClick={()=>setReportPreview(true)}><FileText size={14}/>Exec Report</button><button className="btn primary" onClick={()=>setUploadOpen(true)}><Upload size={14}/>Upload PCAP</button></>}/>
      <div className="kpi-grid"><Stat label="Overall Security Score" value="82 / 100" foot="Good · ↑ 4 points this week" icon={ShieldCheck} accent="var(--c-57d5a0)"/><Stat label="Active IPsec Tunnels" value="12" foot="+2 in last hour" icon={Network}/><Stat label="Security Associations" value="28" foot="24 healthy · 4 attention" icon={Layers3}/><Stat label="Critical Findings" value="3" foot="2 configuration · 1 cryptographic" icon={ShieldAlert} accent="var(--c-ff8b94)"/><Stat label="AI Confidence" value="94.6%" foot="Across analyzed sessions" icon={BrainCircuit} accent="var(--c-c1a5ff)"/></div>
      
      <Panel title="AI-Based Protocol Identification" icon={BrainCircuit} action={<Badge tone="ai">Active Engine</Badge>}>
        <div className="card-body">
          <div className="detail-grid" style={{gridTemplateColumns:'repeat(4, 1fr)', gap:16}}>
            {[
              ['IPsec Protocol','IKEv2 / ESP'],
              ['IKE Version','IKEv2'],
              ['VPN Mode','Tunnel Mode'],
              ['Encryption Algo','AES-256-GCM'],
              ['Authentication','AEAD'],
              ['Key Exchange','DH Group 19'],
              ['SA Characteristics','PFS Enabled · 12h Life'],
              ['Traffic Inference','WhatsApp / Video (ESP-IPsec)']
            ].map(x=><div className="detail-item" key={x[0]}><label>{x[0]}</label><div className="mono" style={{color:'var(--app-blue)', fontSize:12, fontWeight:600}}>{x[1]}</div></div>)}
          </div>
        </div>
      </Panel>
      <div style={{height:14}}/>

      <div className="grid-2"><Panel title="Security Assessment Posture" icon={ShieldCheck} action={<button className="btn small ghost" onClick={()=>navigate('assessment')}>View assessment <ArrowRight size={12}/></button>}><div className="score-layout"><ScoreRing score={82}/><div className="progress-list">{scores.map(([name,value])=><div className="progress-row" key={name}><span>{name}</span><div className="bar-track"><div className={`bar-fill ${value<70?'warn':''}`} style={{width:`${value}%`}}/></div><span className="bar-value">{value}</span></div>)}</div></div></Panel>
      <Panel title="Risk Distribution" icon={AlertTriangle} action={<button className="btn small ghost" onClick={()=>navigate('threats')}>Threat matrix <ArrowRight size={12}/></button>}><div className="donut-wrap">{donut(riskData,'46')}<div className="legend">{riskData.map(x=><div className="legend-row" key={x.name}><span className="legend-name"><i className="legend-dot" style={{background:x.color}}/>{x.name}</span><b className="mono" style={{color:'var(--c-d8e3ec)'}}>{x.value}</b></div>)}</div></div></Panel></div>
      <div className="grid-activity"><Panel title="Traffic Capture Activity" icon={Activity} action={<div className="chart-legend"><span><i style={{background:'var(--c-22b8cf)'}}/>IKE</span><span><i style={{background:'var(--c-3b82f6)'}}/>ESP</span><span><i style={{background:'var(--c-fdb022)'}}/>AH</span><span><i style={{background:'var(--c-8b5cf6)'}}/>Normal</span></div>}>{activityChart()}</Panel><Panel title="Protocol Distribution" icon={Network}><div className="donut-wrap">{donut(protocolData,'4')}<div className="legend">{protocolData.map(x=><div className="legend-row" key={x.name}><span className="legend-name"><i className="legend-dot" style={{background:x.color}}/>{x.name}</span><b className="mono" style={{color:'var(--c-d8e3ec)'}}>{x.value}%</b></div>)}</div></div></Panel></div>
      <div className="grid-crypto"><Panel title="Cryptographic Profile Distribution" icon={LockKeyhole}><div className="distribution-list">{cryptoData.map(x=><div className="distribution-item" key={x.label}><span className="mono">{x.label}</span><div className="bar-track"><div className={`bar-fill ${x.warning?'warn':''}`} style={{width:`${x.value*2}%`}}/></div><span className="mono">{x.value}%</span>{x.warning&&<span style={{gridColumn:'1 / -1',marginTop:-9}}><Badge tone="attention">Review Required</Badge></span>}</div>)}</div></Panel><Panel title="DH Group Distribution" icon={Hexagon}><div className="distribution-list">{[['Group 14',38],['Group 19',31],['Group 20',20],['Group 2',11]].map(([name,value])=><div className="distribution-item" key={name}><span>{name}</span><div className="bar-track"><div className={`bar-fill ${name==='Group 2'?'warn':''}`} style={{width:`${Number(value)*2.3}%`}}/></div><span className="mono">{value}%</span>{name==='Group 2'&&<span style={{gridColumn:'1 / -1',marginTop:-9}}><Badge tone="high">Weak</Badge></span>}</div>)}</div></Panel></div>
      <Panel title="AI Security Insights" icon={Sparkles} action={<button className="btn small ghost" onClick={()=>navigate('insights')}>All insights <ArrowRight size={12}/></button>}><div className="card-body"><div className="insight-list"><div className="insight"><Badge tone="high">High Risk</Badge><div><h4>Legacy SHA-1 authentication detected in VPN-GW-04</h4><p>Affected asset: <span className="mono">VPN-GW-04 / Session 7821</span> · Confidence 98%</p><p className="recommendation">Recommended action: Migrate to SHA-256 or AES-GCM authentication.</p></div><button className="btn small" onClick={()=>navigate('assessment')}>Investigate</button></div><div className="insight"><Badge tone="medium">Medium Risk</Badge><div><h4>PFS disabled for 2 active Security Associations</h4><p>Affected asset: <span className="mono">VPN-GW-04</span> · Confidence 96%</p><p className="recommendation">Enable Perfect Forward Secrecy using DH Group 19 or stronger.</p></div><button className="btn small" onClick={()=>navigate('sas')}>Investigate</button></div><div className="insight"><Badge tone="info">Information</Badge><div><h4>ESP traffic behavior suggests WhatsApp/Video streaming activity</h4><p>Affected asset: <span className="mono">FLOW-8721</span> · Confidence 92%</p></div><button className="btn small" onClick={()=>navigate('classification')}>Investigate</button></div></div></div></Panel>
      <div style={{height:14}}/><Panel title="Recent Security Events" icon={History} action={<button className="btn small ghost" onClick={()=>navigate('traffic')}>View traffic <ArrowRight size={12}/></button>}><div className="table-wrap"><table><thead><tr>{['Time','Source','Destination','Protocol','Encryption','Mode','Risk','AI Confidence'].map(x=><th key={x}>{x}</th>)}</tr></thead><tbody>{[['10:42:18','10.24.18.12','172.16.4.20','ESP','AES-256-GCM','Tunnel','Low','97%'],['10:41:03','10.24.18.18','172.16.4.42','IKEv2','AES-128','Tunnel','High','91%'],['10:39:44','10.10.2.1','172.16.10.1','ESP','AES-256-GCM','Tunnel','Low','96%'],['10:38:27','10.32.1.8','172.16.22.1','ESP','AES-CBC + HMAC','Transport','Medium','88%']].map((r,i)=><tr key={i}>{r.map((v,j)=><td key={j}>{j===1||j===2?<span className="mono">{v}</span>:j===6?<RiskBadge risk={v}/>:v}</td>)}</tr>)}</tbody></table></div></Panel></>;
  }'''

# Since regex across multiple lines is tricky with indentation, let's use string manipulation safely
start_idx = app.find('  function activityChart() {')
end_idx = app.find('  function Traffic() {')
if start_idx != -1 and end_idx != -1:
    app = app[:start_idx] + new_funcs + '\n' + app[end_idx:]
else:
    print("Failed to find replacement boundaries")

with open('src/App.tsx', 'w') as f:
    f.write(app)

print("Overview fully rebuilt!")
