import re

with open('src/App.tsx', 'r') as f:
    app = f.read()

# 1. Update data variables to use premium hex colors
new_risk_data = "const riskData = [{name:'Critical',value:3,color:'#F43F5E'},{name:'High',value:7,color:'#F59E0B'},{name:'Medium',value:12,color:'#FBBF24'},{name:'Low',value:24,color:'#10B981'}];"
app = re.sub(r'const riskData = \[.*?\];', new_risk_data, app)

new_protocol_data = "const protocolData = [{name:'IKEv2',value:62,color:'#00E5FF'},{name:'IKEv1',value:18,color:'#3B82F6'},{name:'ESP',value:15,color:'#8B5CF6'},{name:'AH',value:5,color:'#F59E0B'}];"
app = re.sub(r'const protocolData = \[.*?\];', new_protocol_data, app)

# 2. Update ScoreRing
new_score_ring = '''function ScoreRing({score,size=156}: {score:number;size?:number}) {
  const r=size*.42,c=2*Math.PI*r,stroke=size*.045;
  return <div className="score-ring" style={{width:size,height:size,position:'relative'}}><svg width={size} height={size} style={{filter:'drop-shadow(0 4px 12px rgba(0,229,255,0.15))'}}><defs><linearGradient id="score-ring-gradient" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stopColor="#00E5FF"/><stop offset="100%" stopColor="#8B5CF6"/></linearGradient></defs><circle cx={size/2} cy={size/2} r={r} fill="none" stroke="var(--app-line)" strokeWidth={stroke}/><circle cx={size/2} cy={size/2} r={r} fill="none" stroke={score<70?'#F59E0B':'url(#score-ring-gradient)'} strokeWidth={stroke} strokeLinecap="round" strokeDasharray={`${c*score/100} ${c}`} style={{transition:'stroke-dasharray 1s ease-out'}}/></svg><div className="score-ring-label" style={{display:'flex',flexDirection:'column',alignItems:'center',justifyContent:'center',position:'absolute',inset:0}}><div style={{fontSize:36,fontWeight:700,letterSpacing:'-0.03em',color:'var(--c-f7f9fc)',lineHeight:1}}>{score}</div><div style={{fontSize:10,color:'var(--c-8293a9)',textTransform:'uppercase',letterSpacing:'0.05em',marginTop:6,fontWeight:600}}>{score>=80?'Good Posture':'Moderate Risk'}</div></div></div>;
}'''
app = re.sub(r'function ScoreRing.*?\}', new_score_ring, app, flags=re.DOTALL)

# 3. Update activityChart and donut
new_charts = '''  function activityChart() {
    return <div className="chart-box"><ResponsiveContainer width="100%" height="100%"><AreaChart data={activityData} margin={{top:12,right:12,left:-20,bottom:0}}><defs><linearGradient id="gIke" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#00E5FF" stopOpacity={.25}/><stop offset="100%" stopColor="#00E5FF" stopOpacity={0}/></linearGradient><linearGradient id="gEsp" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#8B5CF6" stopOpacity={.25}/><stop offset="100%" stopColor="#8B5CF6" stopOpacity={0}/></linearGradient><linearGradient id="gAh" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#F59E0B" stopOpacity={.25}/><stop offset="100%" stopColor="#F59E0B" stopOpacity={0}/></linearGradient></defs><CartesianGrid stroke="var(--app-line)" strokeDasharray="4 4" vertical={false}/><XAxis dataKey="time" tick={{fill:'var(--c-8293a9)',fontSize:10}} axisLine={{stroke:'var(--app-line)'}} tickLine={false} dy={8}/><YAxis tick={{fill:'var(--c-8293a9)',fontSize:10}} axisLine={false} tickLine={false} dx={-5}/><Tooltip cursor={{stroke:'var(--app-line)',strokeWidth:1,strokeDasharray:'4 4'}} contentStyle={{background:'rgba(var(--app-bg-rgb), 0.75)',backdropFilter:'blur(16px)',border:'1px solid var(--app-line)',borderRadius:10,color:'var(--c-f7f9fc)',fontSize:11,boxShadow:'0 8px 32px rgba(0,0,0,0.12)',padding:'8px 12px'}}/><Area type="monotone" dataKey="ike" stroke="#00E5FF" fill="url(#gIke)" strokeWidth={2} name="IKE packets" activeDot={{r:4,fill:"#00E5FF",strokeWidth:0}}/><Area type="monotone" dataKey="esp" stroke="#8B5CF6" fill="url(#gEsp)" strokeWidth={2} name="ESP packets" activeDot={{r:4,fill:"#8B5CF6",strokeWidth:0}}/><Area type="monotone" dataKey="ah" stroke="#F59E0B" fill="url(#gAh)" strokeWidth={2} name="AH packets" activeDot={{r:4,fill:"#F59E0B",strokeWidth:0}}/><Area type="monotone" dataKey="normal" stroke="#475569" fill="none" strokeWidth={1.5} name="Normal traffic"/></AreaChart></ResponsiveContainer></div>;
  }
  function donut(data:any[],centerText?:string) { return <div style={{width:160,height:160,position:'relative',flexShrink:0}}><ResponsiveContainer width="100%" height="100%"><PieChart><Pie data={data} dataKey="value" nameKey="name" innerRadius={60} outerRadius={72} stroke="var(--app-surface)" strokeWidth={3} paddingAngle={0}>{data.map((entry:any,index:number)=><Cell key={index} fill={entry.color}/>)}</Pie><Tooltip cursor={false} contentStyle={{background:'rgba(var(--app-bg-rgb), 0.75)',backdropFilter:'blur(16px)',border:'1px solid var(--app-line)',borderRadius:10,color:'var(--c-f7f9fc)',fontSize:11,boxShadow:'0 8px 32px rgba(0,0,0,0.12)',padding:'8px 12px'}}/></PieChart></ResponsiveContainer><div style={{position:'absolute',inset:0,display:'grid',placeContent:'center',textAlign:'center',pointerEvents:'none'}}><strong style={{fontSize:24,color:'var(--c-f7f9fc)',fontWeight:600,letterSpacing:'-0.02em'}}>{centerText||data.reduce((a:any,b:any)=>a+b.value,0)}</strong><span style={{fontSize:10,color:'var(--c-8293a9)',marginTop:-2,textTransform:'uppercase',fontWeight:500,letterSpacing:'0.05em'}}>events</span></div></div>; }'''

app = re.sub(r'  function activityChart\(\) \{.*?  \}\n  function donut.*?  \}', new_charts, app, flags=re.DOTALL)

with open('src/App.tsx', 'w') as f:
    f.write(app)

# 4. Update index.css for .bar-track and .bar-fill
with open('src/index.css', 'r') as f:
    css = f.read()

# Make progress bars sleeker
css = re.sub(r'\.bar-track\s*\{[^}]*\}', '.bar-track { background: var(--app-line); height: 6px; border-radius: 4px; overflow: hidden; width: 100%; }', css)
css = re.sub(r'\.bar-fill\s*\{[^}]*\}', '.bar-fill { height: 100%; border-radius: 4px; background: linear-gradient(90deg, #00E5FF, #8B5CF6); transition: width 0.8s cubic-bezier(0.16, 1, 0.3, 1); }', css)
css = re.sub(r'\.bar-fill\.warn\s*\{[^}]*\}', '.bar-fill.warn { background: linear-gradient(90deg, #F59E0B, #F43F5E); }', css)

# Make legend match premium aesthetics
css = re.sub(r'\.legend-dot\s*\{[^}]*\}', '.legend-dot { width: 8px; height: 8px; border-radius: 50%; display: inline-block; }', css)

# Fix .chart-legend
css = re.sub(r'\.chart-legend\s*\{[^}]*\}', '.chart-legend { display: flex; gap: 16px; font-size: 11px; color: var(--c-8293a9); font-weight: 500; text-transform: uppercase; letter-spacing: 0.05em; }', css)

with open('src/index.css', 'w') as f:
    f.write(css)

print("Graphs and visuals completely upgraded to premium aesthetic!")
