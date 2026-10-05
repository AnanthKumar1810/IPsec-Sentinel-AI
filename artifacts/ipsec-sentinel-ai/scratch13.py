import re

with open('src/App.tsx', 'r') as f:
    app = f.read()

new_overview = '''  function Overview() {
    const scores: [string, number][]=[['Cryptography',91],['Configuration',78],['SA Parameters',94],['Replay Protection',96],['Metadata Exposure',66]];
    return <><PageHead title="Security Overview" subtitle="Real-time visibility into IPsec VPN security posture, protocol behavior and encrypted traffic intelligence." actions={<><button className="btn" onClick={()=>navigate('testbed')}><Zap size={14}/>VPN Testbed</button><button className="btn" onClick={()=>navigate('threats')}><Target size={14}/>Threat Matrix</button><button className="btn" onClick={()=>setReportPreview(true)}><FileText size={14}/>Exec Report</button><button className="btn primary" onClick={()=>setUploadOpen(true)}><Upload size={14}/>Upload PCAP</button></>}/>
      <div className="kpi-grid" style={{marginBottom: 24}}><Stat label="Overall Security Score" value="82 / 100" foot="Good · ↑ 4 points this week" icon={ShieldCheck} accent="var(--c-57d5a0)"/><Stat label="Active IPsec Tunnels" value="12" foot="+2 in last hour" icon={Network}/><Stat label="Security Associations" value="28" foot="24 healthy · 4 attention" icon={Layers3}/><Stat label="Critical Findings" value="3" foot="2 configuration · 1 cryptographic" icon={ShieldAlert} accent="var(--c-ff8b94)"/><Stat label="AI Confidence" value="94.6%" foot="Across analyzed sessions" icon={BrainCircuit} accent="var(--c-c1a5ff)"/></div>
      
      {/* Primary Visual Row */}
      <div style={{display:'grid', gridTemplateColumns:'2fr 1fr', gap:24, marginBottom:24}}>
        <Panel title="Traffic Capture Activity" icon={Activity} action={<div className="chart-legend"><span><i style={{background:'#00E5FF'}}/>IKE</span><span><i style={{background:'#8B5CF6'}}/>ESP</span><span><i style={{background:'#F59E0B'}}/>AH</span><span><i style={{background:'#475569'}}/>Normal</span></div>}>
          <div style={{height: 320}}>{activityChart()}</div>
        </Panel>
        
        <Panel title="Security Posture" icon={ShieldCheck} action={<button className="btn small ghost" onClick={()=>navigate('assessment')}>Details <ArrowRight size={12}/></button>}>
          <div style={{display:'flex', flexDirection:'column', alignItems:'center', padding: '24px 0'}}>
            <ScoreRing score={82}/>
            <div className="progress-list" style={{width:'100%', marginTop: 32}}>
              {scores.map(([name,value])=><div className="progress-row" key={name} style={{marginBottom: 16}}><span>{name}</span><div className="bar-track"><div className={`bar-fill ${value<70?'warn':''}`} style={{width:`${value}%`}}/></div><span className="bar-value">{value}</span></div>)}
            </div>
          </div>
        </Panel>
      </div>

      {/* Secondary Visual Row */}
      <div style={{display:'grid', gridTemplateColumns:'1fr 1fr 1fr', gap:24, marginBottom:24}}>
        <Panel title="AI Protocol Identification" icon={BrainCircuit} action={<Badge tone="ai">Active</Badge>}>
          <div className="card-body" style={{padding: '20px 24px'}}>
            <div style={{display:'flex', flexDirection:'column', gap: 16}}>
              {[
                ['IPsec Mode','IKEv2 / ESP Tunnel'],
                ['Encryption Algo','AES-256-GCM'],
                ['Key Exchange','DH Group 19'],
                ['SA Characteristics','PFS Enabled · 12h Life'],
                ['Traffic Inference','Video (ESP-IPsec)']
              ].map(x=><div key={x[0]} style={{display:'flex', justifyContent:'space-between', paddingBottom: 12, borderBottom:'1px solid var(--app-line)'}}>
                <span style={{color:'var(--c-8293a9)', fontWeight:500}}>{x[0]}</span>
                <span className="mono" style={{color:'var(--app-blue)', fontWeight:600}}>{x[1]}</span>
              </div>)}
            </div>
          </div>
        </Panel>
        
        <Panel title="Protocol Distribution" icon={Network}>
          <div style={{display:'flex', flexDirection:'column', alignItems:'center', justifyContent:'center', height:'100%', padding:'24px 0'}}>
            {donut(protocolData,'4')}
            <div className="legend" style={{marginTop: 24, display:'grid', gridTemplateColumns:'1fr 1fr', gap: 12, width:'100%', padding:'0 24px'}}>
              {protocolData.map(x=><div className="legend-row" key={x.name} style={{justifyContent:'space-between'}}><span className="legend-name"><i className="legend-dot" style={{background:x.color}}/>{x.name}</span><b className="mono" style={{color:'var(--c-d8e3ec)'}}>{x.value}%</b></div>)}
            </div>
          </div>
        </Panel>
        
        <Panel title="Risk Distribution" icon={AlertTriangle}>
          <div style={{display:'flex', flexDirection:'column', alignItems:'center', justifyContent:'center', height:'100%', padding:'24px 0'}}>
            {donut(riskData,'46')}
            <div className="legend" style={{marginTop: 24, display:'grid', gridTemplateColumns:'1fr 1fr', gap: 12, width:'100%', padding:'0 24px'}}>
              {riskData.map(x=><div className="legend-row" key={x.name} style={{justifyContent:'space-between'}}><span className="legend-name"><i className="legend-dot" style={{background:x.color}}/>{x.name}</span><b className="mono" style={{color:'var(--c-d8e3ec)'}}>{x.value}</b></div>)}
            </div>
          </div>
        </Panel>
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

# Replace the existing Overview function
app = re.sub(r'  function Overview\(\) \{.*?  \}\n  function Traffic\(\) \{', new_overview + '\n  function Traffic() {', app, flags=re.DOTALL)

with open('src/App.tsx', 'w') as f:
    f.write(app)

print("Overview restructured to be ultra-premium and airy.")
