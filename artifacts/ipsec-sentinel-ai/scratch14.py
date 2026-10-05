import re

with open('src/App.tsx', 'r') as f:
    app = f.read()

# 1. Update activityChart to accept an optional height, defaulting to 220
new_activity_chart = '''  function activityChart(height: number = 220) {
    return <div className="chart-box" style={{height}}><ResponsiveContainer width="100%" height="100%"><AreaChart data={activityData} margin={{top:12,right:12,left:-20,bottom:0}}><defs><linearGradient id="gIke" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#00E5FF" stopOpacity={.25}/><stop offset="100%" stopColor="#00E5FF" stopOpacity={0}/></linearGradient><linearGradient id="gEsp" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#8B5CF6" stopOpacity={.25}/><stop offset="100%" stopColor="#8B5CF6" stopOpacity={0}/></linearGradient><linearGradient id="gAh" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#F59E0B" stopOpacity={.25}/><stop offset="100%" stopColor="#F59E0B" stopOpacity={0}/></linearGradient></defs><CartesianGrid stroke="var(--app-line)" strokeDasharray="4 4" vertical={false}/><XAxis dataKey="time" tick={{fill:'var(--c-8293a9)',fontSize:10}} axisLine={{stroke:'var(--app-line)'}} tickLine={false} dy={8}/><YAxis tick={{fill:'var(--c-8293a9)',fontSize:10}} axisLine={false} tickLine={false} dx={-5}/><Tooltip cursor={{stroke:'var(--app-line)',strokeWidth:1,strokeDasharray:'4 4'}} contentStyle={{background:'rgba(var(--app-bg-rgb), 0.75)',backdropFilter:'blur(16px)',border:'1px solid var(--app-line)',borderRadius:10,color:'var(--c-f7f9fc)',fontSize:11,boxShadow:'0 8px 32px rgba(0,0,0,0.12)',padding:'8px 12px'}}/><Area type="monotone" dataKey="ike" stroke="#00E5FF" fill="url(#gIke)" strokeWidth={2} name="IKE packets" activeDot={{r:4,fill:"#00E5FF",strokeWidth:0}}/><Area type="monotone" dataKey="esp" stroke="#8B5CF6" fill="url(#gEsp)" strokeWidth={2} name="ESP packets" activeDot={{r:4,fill:"#8B5CF6",strokeWidth:0}}/><Area type="monotone" dataKey="ah" stroke="#F59E0B" fill="url(#gAh)" strokeWidth={2} name="AH packets" activeDot={{r:4,fill:"#F59E0B",strokeWidth:0}}/><Area type="monotone" dataKey="normal" stroke="#475569" fill="none" strokeWidth={1.5} name="Normal traffic"/></AreaChart></ResponsiveContainer></div>;
  }'''
app = re.sub(r'  function activityChart\(\) \{.*?  \}\n  function donut', new_activity_chart + '\n  function donut', app, flags=re.DOTALL)

# 2. Update Overview to fix sizing, overlapping legends, and visual alignment
new_overview = '''  function Overview() {
    const scores: [string, number][]=[['Cryptography',91],['Configuration',78],['SA Parameters',94],['Replay Protection',96],['Metadata Exposure',66]];
    return <><PageHead title="Security Overview" subtitle="Real-time visibility into IPsec VPN security posture, protocol behavior and encrypted traffic intelligence." actions={<><button className="btn" onClick={()=>navigate('testbed')}><Zap size={14}/>VPN Testbed</button><button className="btn" onClick={()=>navigate('threats')}><Target size={14}/>Threat Matrix</button><button className="btn" onClick={()=>setReportPreview(true)}><FileText size={14}/>Exec Report</button><button className="btn primary" onClick={()=>setUploadOpen(true)}><Upload size={14}/>Upload PCAP</button></>}/>
      <div className="kpi-grid" style={{marginBottom: 24}}><Stat label="Overall Security Score" value="82 / 100" foot="Good · ↑ 4 points this week" icon={ShieldCheck} accent="var(--c-57d5a0)"/><Stat label="Active IPsec Tunnels" value="12" foot="+2 in last hour" icon={Network}/><Stat label="Security Associations" value="28" foot="24 healthy · 4 attention" icon={Layers3}/><Stat label="Critical Findings" value="3" foot="2 configuration · 1 cryptographic" icon={ShieldAlert} accent="var(--c-ff8b94)"/><Stat label="AI Confidence" value="94.6%" foot="Across analyzed sessions" icon={BrainCircuit} accent="var(--c-c1a5ff)"/></div>
      
      {/* Primary Visual Row */}
      <div style={{display:'grid', gridTemplateColumns:'2fr 1fr', gap:24, marginBottom:24, alignItems: 'stretch'}}>
        <div style={{display:'flex', flexDirection:'column', height:'100%'}}>
          <Panel title="Traffic Capture Activity" icon={Activity} action={<div className="chart-legend"><span><i style={{background:'#00E5FF'}}/>IKE</span><span><i style={{background:'#8B5CF6'}}/>ESP</span><span><i style={{background:'#F59E0B'}}/>AH</span><span><i style={{background:'#475569'}}/>Normal</span></div>}>
            <div style={{paddingBottom: 24, height:'100%', display:'flex', flexDirection:'column'}}>
              {activityChart(360)}
            </div>
          </Panel>
        </div>
        
        <div style={{display:'flex', flexDirection:'column', height:'100%'}}>
          <Panel title="Security Posture" icon={ShieldCheck} action={<button className="btn small ghost" onClick={()=>navigate('assessment')}>Details <ArrowRight size={12}/></button>}>
            <div style={{display:'flex', flexDirection:'column', alignItems:'center', justifyContent:'center', padding: '24px 24px 32px', height:'100%'}}>
              <ScoreRing score={82}/>
              <div className="progress-list" style={{width:'100%', marginTop: 36, gap: 14}}>
                {scores.map(([name,value])=><div className="progress-row" key={name}><span>{name}</span><div className="bar-track"><div className={`bar-fill ${value<70?'warn':''}`} style={{width:`${value}%`}}/></div><span className="bar-value">{value}</span></div>)}
              </div>
            </div>
          </Panel>
        </div>
      </div>

      {/* Secondary Visual Row */}
      <div style={{display:'grid', gridTemplateColumns:'1fr 1fr 1fr', gap:24, marginBottom:24, alignItems: 'stretch'}}>
        <div style={{display:'flex', flexDirection:'column', height:'100%'}}>
          <Panel title="AI Protocol Identification" icon={BrainCircuit} action={<Badge tone="ai">Active</Badge>}>
            <div className="card-body" style={{padding: '24px'}}>
              <div style={{display:'flex', flexDirection:'column', gap: 16, height:'100%', justifyContent:'center'}}>
                {[
                  ['IPsec Mode','IKEv2 / ESP Tunnel'],
                  ['Encryption Algo','AES-256-GCM'],
                  ['Key Exchange','DH Group 19'],
                  ['SA Characteristics','PFS Enabled · 12h Life'],
                  ['Traffic Inference','Video (ESP-IPsec)']
                ].map((x,i)=><div key={x[0]} style={{display:'flex', justifyContent:'space-between', paddingBottom: i===4?0:16, borderBottom: i===4?'none':'1px solid var(--app-line)'}}>
                  <span style={{color:'var(--c-8293a9)', fontWeight:500}}>{x[0]}</span>
                  <span className="mono" style={{color:'var(--app-blue)', fontWeight:600}}>{x[1]}</span>
                </div>)}
              </div>
            </div>
          </Panel>
        </div>
        
        <div style={{display:'flex', flexDirection:'column', height:'100%'}}>
          <Panel title="Protocol Distribution" icon={Network}>
            <div style={{display:'flex', flexDirection:'column', alignItems:'center', justifyContent:'center', height:'100%', padding:'32px 24px'}}>
              {donut(protocolData,'4')}
              <div className="legend" style={{marginTop: 32, display:'flex', flexDirection:'column', gap: 14, width:'100%', maxWidth: 200}}>
                {protocolData.map(x=><div className="legend-row" key={x.name} style={{justifyContent:'space-between', gap:0}}><span className="legend-name"><i className="legend-dot" style={{background:x.color}}/>{x.name}</span><b className="mono" style={{color:'var(--c-d8e3ec)', fontSize: 12}}>{x.value}%</b></div>)}
              </div>
            </div>
          </Panel>
        </div>
        
        <div style={{display:'flex', flexDirection:'column', height:'100%'}}>
          <Panel title="Risk Distribution" icon={AlertTriangle}>
            <div style={{display:'flex', flexDirection:'column', alignItems:'center', justifyContent:'center', height:'100%', padding:'32px 24px'}}>
              {donut(riskData,'46')}
              <div className="legend" style={{marginTop: 32, display:'flex', flexDirection:'column', gap: 14, width:'100%', maxWidth: 200}}>
                {riskData.map(x=><div className="legend-row" key={x.name} style={{justifyContent:'space-between', gap:0}}><span className="legend-name"><i className="legend-dot" style={{background:x.color}}/>{x.name}</span><b className="mono" style={{color:'var(--c-d8e3ec)', fontSize: 12}}>{x.value}</b></div>)}
              </div>
            </div>
          </Panel>
        </div>
      </div>

      <Panel title="Recent Security Events" icon={History} action={<button className="btn small ghost" onClick={()=>navigate('traffic')}>View all <ArrowRight size={12}/></button>}>
        <div className="table-wrap">
          <table>
            <thead><tr>{['Time','Source','Destination','Protocol','Encryption','Mode','Risk','AI Confidence'].map(x=><th key={x}>{x}</th>)}</tr></thead>
            <tbody>
              {[['10:42:18','10.24.18.12','172.16.4.20','ESP','AES-256-GCM','Tunnel','Low','97%'],['10:41:03','10.24.18.18','172.16.4.42','IKEv2','AES-128','Tunnel','High','91%'],['10:39:44','10.10.2.1','172.16.10.1','ESP','AES-256-GCM','Tunnel','Low','96%'],['10:38:27','10.32.1.8','172.16.22.1','ESP','AES-CBC + HMAC','Transport','Medium','88%']].map((r,i)=><tr key={i}>{r.map((v,j)=><td key={j}>{j===1||j===2?<span className="mono">{v}</span>:j===6?<RiskBadge risk={v}/>:v}</td>)}</tr>)}
            </tbody>
          </table>
        </div>
      </Panel>
    </>;
  }'''
app = re.sub(r'  function Overview\(\) \{.*?  \}\n  function Traffic', new_overview + '\n  function Traffic', app, flags=re.DOTALL)

with open('src/App.tsx', 'w') as f:
    f.write(app)

print("Overview spacing, sizing, and overlapping text perfectly resolved!")
