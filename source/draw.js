const art={
 lattice:['纵坐标对应的素数',1,6,4,'二次互反律的格点计数。固定横坐标对应的素数为七。不同素数给出的直线不经过矩形内的格点。'],
 orbit:['模五的可逆剩余类',1,4,2,'乘二与乘三给出互逆的四循环。它们的循环型相同，对应的带标记置换不同。'],
 torus:['第二基向量的第一坐标',0,4,1,'五阶扭点群中的基变换。空心圆标出第二基向量生成的循环子群，其五个水平平移覆盖全部扭点。'],
 trial:['参考作用的乘数',1,4,2,'模五单位群上乘三的作用与四个参考作用的比较。深色部分是前两个因子的基准值，橙色增量为相对置换的秩距离的一半。'],
 paths:['长路径的输入值',0,4,2,'二阶方格上的三条路径。圆形表示校验顶点，方形表示复制顶点。边标记为模五的剩余类。'],
 order:['有向消元次序',1,8,8,'三维格点中的消元。方框内分别标记格点坐标与输出值。右侧给出当前格点的两个已知输入。'],
 pair:['正向投影角',0,359,27,'单位端口权重下的正反向通量。橙色与蓝色分别标记两个方向的极值点。通量之和为三角形投影宽度的四倍。'],
 rook:['零一矩阵的支集',0,3,2,'支集的行列度数与矩阵秩。第一行和第一列的并集含七个非零元，所得矩阵的秩仅为二。'],
 shelf:['内乘的指标',1,3,3,'外乘与内乘的反交换关系。初始外积的指标为一与三，外乘指标为二。两种复合的符号由基向量的相对次序确定。'],
 pole:['单位向量的方向角',0,359,22,'六个极点的支撑函数。取最大值的极点随方向改变，两个相邻极点取值相等的方向给出角区边界。'],
 xor:['二进制三元组的编码',0,7,3,'二阶加法张量的特征展开。常值特征与符号特征的三重乘积的平均值等于偶和关系的指示函数。'],
 budget:['相对范数误差',0,64,8,'双误差估计中的三个比例。固定分母指数与整除指数之比为二分之一，改变范数误差可确定正主项的允许范围。'],
 check:['待定端口',0,2,0,'模五校验方程。已知两个端口的取值，第三个指标由零和关系确定，随后由复制映射传至相邻校验顶点。'],
 rhombus:['半对角线与边的夹角',10,80,26,'边长为一的菱形族。两项和的最大边维数积下界随嵌入改变，最优方向由相应对数权重确定。'],
 sunzi:['模三十的剩余类',0,29,23,'四元余数关系的三个素数分量。同一三角形的三个顶点对应同一个共享指标。'],
 triangle:['顶点到基边的距离',0,100,80,'向二元共享指标加入第三点所导致的半周长增量，等于该点到内切圆的切线长。'],
 heron:['直线方向角',0,179,35,'过三角形重心的直线所产生的二分。图中固定平移参数。所列条件概率按平移及方向共同平均计算。'],
 cuts:['单条线的对数维数',1,10,2,'直线三点上的直和。两个二分的最大展平秩来自不同的直和分量，展平积分与谱点计算给出不同结果。'],
 latin:['投影法线的方向角',0,180,60,'正方形对边的两个投影区间。深色粗线表示区间的交集。'],
 arc:['第一种展平的秩指数',0,200,120,'两种配对分解的可行指数区域。圆弧为第一象限中的边界，靠近原点的一侧不可行。'],
 rectangle:['辅助点距原点的距离',0,100,32,'两种配对对应的张量网络。四个端点固定，辅助点沿坐标轴移动。虚线分别表示两个分解指标。'],
 slide:['线段上位置的百分比',0,100,56,'沿固定三角形的一边移动第四点。凸包保持不变，四因子群码张量的对数谱值随位置变化。']
}
function draw(id,v){
 const green='#225381',gold='#b55128',ink='#142c42',mute='#819697',light='#c2d1e1',blue='#e6eef8'
 let body='',L=(x,y,u,w,c=ink,z=1.65,d='')=>body+='<line x1="'+x+'" y1="'+y+'" x2="'+u+'" y2="'+w+'" stroke="'+c+'" stroke-width="'+z+'" stroke-dasharray="'+d+'" stroke-linecap="round"/>',
 T=(x,y,s,c=ink,f=16,a='middle')=>body+='<text x="'+x+'" y="'+y+'" text-anchor="'+a+'" fill="'+c+'" font-size="'+f+'">'+s+'</text>',
 C=(x,y,r,c=ink,sc='none')=>body+='<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+c+'" stroke="'+sc+'" stroke-width="1.5"/>',
 P=(pts,c=ink,b='none')=>body+='<polygon points="'+pts.map(p=>p.join(',')).join(' ')+'" fill="'+b+'" stroke="'+c+'" stroke-width="1.7"/>',
 info=(y,s,c=ink,size=17)=>T(343,y,s,c,size,'start'),
 dot=(x,y,s,dx=0,dy=-12,c=ink)=>{C(x,y,4,c);T(x+dx,y+dy,s,c,16)},
 fix=x=>x.toFixed(3),out=String(v),pi=Math.PI,state='';
 const arrow=(x,y,X,Y,c,z=2)=>{
  const r=Math.hypot(X-x,Y-y),dx=(X-x)/r,dy=(Y-y)/r
  L(x,y,X-6*dx,Y-6*dy,c,z)
  P([[X,Y],[X-9*dx-4*dy,Y-9*dy+4*dx],[X-9*dx+4*dy,Y-9*dy-4*dx]],c,c)
 }
 const slab=(x,y,w,h,col,fill)=>P([[x-w/2,y-h/2],[x+w/2,y-h/2],[x+w/2,y+h/2],[x-w/2,y+h/2]],col,fill)
 const peach='#f6e8df'
 if(id==='lattice'){
 const q=[0,3,5,7,11,13,17][v], step=174/((q+1)/2)
 let low=0,high=0,equal=0
 const Y=i=>205-i*step,X=i=>55+65*i
 arrow(55,205,312,205,ink);arrow(55,205,55,12,ink)
 L(55,205,X(3.65),Y(q/7*3.65),mute,1.7)
 for(let j=1;j<=(q-1)/2;j++){T(36,Y(j)+5,j,mute,14)
 for(let i=1;i<=3;i++){
 let c=ink
 if(i*q>7*j){low++;c=green}else if(i*q<7*j){high++;c=gold}else equal++
 C(X(i),Y(j),5.3,c)
 }}
 for(let i=1;i<=3;i++)T(X(i),225,i,mute,14)
 info(43,'两轴取 7 与 '+q,ink,20);info(88,'线下　'+low+' 点',green,18);info(123,'压线　'+equal+' 点',ink,18);info(158,'线上方　'+high+' 点',gold,18)
 info(206,q===7?'两数相等，出现压线的点':'每点恰归一边',q===7?gold:green,16)
 out=String(q)
 }else if(id==='orbit'||id==='trial'){
 const u=id==='trial'?3:v, mul=id==='trial'?([0,1,3,2,4][v]*3)%5:u
 let cycles=[],seen=new Set()
 for(let i=1;i<5;i++)if(!seen.has(i)){
 let a=[],j=i
 while(!seen.has(j)){a.push(j);seen.add(j);j=mul*j%5}
 cycles.push(a)
 }
 const r=4-cycles.length
 if(id==='orbit'){
 let X=i=>-8+i*74
 for(let i=1;i<5;i++){
 let j=(i*mul)%5,c=i==1?gold:green
 arrow(X(i),61,X(j),171,c,i==1?2.7:1.7)
 for(let y of [37,195]){C(X(i),y,18,blue,green);T(X(i),y+6,i,ink,17)}
 }
 info(42,'取余后乘 '+mul,green,19)
 info(82,'从 1 出发',ink,16)
 info(117,cycles[0].concat([1]).join(' → '),gold,19)
 info(177,'圈数　'+cycles.length,ink,17);info(206,'对换　'+r+' 次',ink,17)
 }else{
 T(153,35,'给定作用　乘三',ink,17)
 for(let i=1;i<=4;i++){
 const a=(3*[0,1,3,2,4][i])%5,j=a===1?0:a===4?2:3,y=40+i*39
 T(33,y+5,'乘'+i,i===v?gold:mute,15)
 slab(135,y,148,16,green,green)
 if(j)slab(209+j*9.25,y,j*18.5,16,gold,gold)
 T(295,y+5,4+j/2,i===v?gold:ink,16)
 if(i===v)arrow(3,y,12,y,gold,1)
 }
 info(48,'以乘 '+v+' 为准',ink,18)
 info(89,'相对动作　乘 '+mul,green,17)
 info(124,'分成 '+cycles.length+' 圈',green,17)
 info(158,'相差 '+r+' 次对换',green,17)
 info(203,r?'增量 '+r/2:'增量为零',gold,20)
 }
 }else if(id==='torus'){
 let X=i=>66+43*i,Y=j=>200-42*j
 for(let i=0;i<5;i++){L(X(i),Y(0),X(i),Y(4),light,1.4);L(X(0),Y(i),X(4),Y(i),light,1.4)}
 for(let i=0;i<5;i++)for(let j=0;j<5;j++){C(X(i),Y(j),3,mute);if(i===v*j%5)C(X(i),Y(j),10,'none',gold)}
 arrow(X(0),Y(0),X(v),Y(1),gold);arrow(X(0),Y(0),X(1),Y(0),green)
 C(X(0),Y(0),5,ink);C(X(1),Y(0),6,green);C(X(v),Y(1),6,gold)
 T(X(1),225,'P',green);T(X(v)+19,Y(1)+2,'Q′',gold)
 info(42,'P  =  (1, 0)',green,20);info(79,'Q′ =  ('+v+', 1)',gold,20)
 info(126,'每一横排恰有一个空圈',ink,16)
 info(160,'从空圈沿 P 走五步',ink,16)
 info(192,'这一排全部走到',ink,16)
 }else if(id==='paths'){
  T(39,25,'输入',green);T(310,25,'圆形校验　方框复制',ink);T(581,25,'输出',green)
  const neg=n=>(5-n)%5
  for(const [y,row,xs,nums,c] of [
   [65,[21,11,12],[97,310,523],[1,4,4,1],green],
   [130,[31,21,22,12,13],[97,203,310,417,523],[v,neg(v),neg(v),v,v,neg(v)],gold],
   [195,[32,22,23],[97,310,523],[4,1,1,4],green]
  ]){
   T(39,y+7,nums[0],c,21);T(581,y+7,nums[nums.length-1],c,21)
   for(let i=0;i<xs.length;i++){
    const x=xs[i]
    if(i%2)slab(x,y,46,37,c,c===gold?peach:blue)
    else C(x,y,21,'none',c)
    T(x,y+6,row[i],c,17)
    if(i){
     arrow(xs[i-1]+26,y,x-27,y,c)
     T((xs[i-1]+x)/2,y-9,nums[i],ink,16)
    }
   }
   arrow(53,y,71,y,c);arrow(549,y,567,y,c)
  }
  out=String(v);state='长路从 '+v+' 起，经过两格，输出 '+neg(v)+'。'
 }else if(id==='order'){
  const cells=[211,212,221,222,111,112,121,122],numbers=[2,2,2,2,2,2,1,1]
  const index=v-1, o=cells[index], y=o+100
  const needed=[y-10,y-1].map(num=>cells.indexOf(num))
  const center=k=>[75+147*Math.floor(k/4),57+45*(k%4)]
  for(let j=0;j<2;j++)T(75+j*147,23,'第一栏是'+(j?'一':'二'),green)
  for(const k of needed)if(k>=0)arrow(125,center(k)[1],172,center(index)[1],gold)
  cells.forEach((n,k)=>{
   const [x,y]=center(k),curr=k===index,col=curr?gold:k<index?green:mute
   slab(x,y,93,32,col,curr?peach:k<index?blue:'none')
   T(x-16,y+6,n,col,17);T(x+26,y+6,k<=index?numbers[k]:'·',col,18)
  })
  L(299,17,299,217,light)
  T(457,30,'当前格点 '+o+' 格',gold,19)
  T(457,61,'先做 '+y+' 处校验',ink,17)
  const args=needed.map((k,i)=>k<0?i+1:numbers[k])
  needed.forEach((k,i)=>{
   const yy=98+i*34
   T(349,yy,'bc'[i]+' 口',green,17)
   T(454,yy,k<0?'边界输入':cells[k]+' 的输出',ink,16)
   T(566,yy,args[i],green,19)
  })
  L(332,151,582,151,light)
  T(457,183,args[0]+' + '+args[1]+' + '+numbers[index]+' = 5',ink,20)
  T(457,214,'节点输出 '+numbers[index],gold,17)
  out='第 '+v+' 格';state='当前是 '+o+' 格，两口分别为 '+args.join('、')+'，输出 '+numbers[index]+'。'
 }else if(id==='pair'){
  const t=v*pi/180,c=Math.cos(t),s=Math.sin(t),h=[3*c,4*s,0].map(x=>Math.abs(x)<1e-10?0:x)
  const order=[0,1,2].sort((a,b)=>h[b]-h[a]),big=order[0],small=order[2],pts=[[211,177],[103,33],[103,177]]
  const incoming=i=>['a','b','c'].filter((_,j)=>j!==i).join('、')
  const sum=h.reduce((p,q)=>p+q),f=19*sum+4*h[big],b=-19*sum-4*h[small]
  P(pts,ink,blue)
  pts.forEach(([x,y],i)=>{
   const col=i===big?gold:i===small?green:ink
   C(x,y,5,col);T(x+[17,-16,-28][i],y+[7,-2,15][i],'abc'[i],col,19)
  })
  arrow(139,129,139+77*c,129-77*s,gold,2.8);C(139,129,3,gold)
  T(142,222,'三角形　宽度 '+fix(h[big]-h[small]),ink,15)
  L(278,12,278,222,light)
  T(357,30,'选中的外口',ink,16);T(541,30,'有向和',ink,16)
  for(const [y,label,n,amount,col] of [[69,'正向',big,f,gold],[105,'反向',small,b,green]]){
   T(320,y,label,col,16);T(415,y,incoming(n),col,18);T(541,y,fix(amount),col,18)
  }
  L(301,127,597,127,light)
  T(449,164,'两向之和   '+fix(f+b),ink,20)
  const tie=h.some((a,i)=>h.some((b,j)=>i!==j&&a===b))
  T(449,205,tie?'极值点不唯一':'与四倍宽度相同',mute,16)
  out=v+'°';state='正选 '+incoming(big)+'，反选 '+incoming(small)+'，两向之和 '+fix(f+b)+'。'
 }else if(id==='rook'){
  const title=['对角线','左上角单点','第一行和第一列','全一矩阵'][v]
  const has=(i,j)=>[i===j,i===0&&j===0,i===0||j===0,true][v]
  const xs=[0,1,2,3],col=v===2?gold:green
  for(let i=0;i<=4;i++){
   L(51,26+42*i,219,26+42*i,light)
   L(51+42*i,26,51+42*i,194,light)
  }
  for(const i of xs){
   const n=xs.filter(j=>has(i,j)).length
   T(245,53+42*i,n,col,17);T(72+42*i,219,n,col,17)
   for(const j of xs)if(has(i,j))C(72+42*j,47+42*i,9,col)
  }
  L(281,15,281,219,light)
  T(448,37,title,ink,20)
  T(448,80,'非零元 '+[4,1,7,16][v]+' 个',green,18)
  T(448,118,'矩阵的秩为 '+[4,1,2,1][v],col,21)
  T(448,171,['每行每列都能唯一补全','支集为单点','各行与各列均非零','行列指标独立'][v],ink,16)
  T(448,203,['四种输入各有一条记录','其他三行全为零','无同时唯一补全的元组','行度数均为四'][v],ink,16)
  out=title;state='现在是'+title+'，矩阵秩为 '+[4,1,2,1][v]+'。'
 }else if(id==='shelf'){
  const step=(a,j,add)=>{
   if(!a||a[1].includes(j)===add)return null
   const s=a[0]*(-1)**a[1].filter(i=>i<j).length
   return [s,add?[...a[1],j].sort():a[1].filter(i=>i!==j)]
  }
  const start=[1,[1,3]],mid=[step(start,2,true),step(start,v,false)]
  const ends=[step(mid[0],v,false),step(mid[1],2,true)]
  const label=a=>a?(a[0]<0?'−':'+')+'['+a[1].join('')+']':'零向量'
  for(let i=0;i<2;i++){
   const y=48+i*86,c=i?gold:green
   T(53,y+7,'[13]',ink,19)
   arrow(91,y,217,y,c)
   T(154,y-10,i?'取 '+v:'插 2',c,16)
   T(286,y+7,label(mid[i]),c,21)
   arrow(355,y,473,y,c)
   T(414,y-10,i?'插 2':'取 '+v,c,16)
   slab(539,y,102,46,c,i?peach:blue);T(539,y+7,label(ends[i]),c,21)
  }
  L(27,175,593,175,light)
  T(310,211,v===2?'两项之和为 [13]':'两项符号相反，相加得零向量',ink,19)
  out='取 '+v+' 号';state='先插再取得 '+label(ends[0])+'，先取再插得 '+label(ends[1])+'。'
 }else if(id==='pole'){
  const t=v*pi/180,c=Math.cos(t),s=Math.sin(t),p=[[2,0],[0,2],[-2,2],[-2,0],[0,-2],[2,-2]]
  const screen=([x,y])=>[148+38*x,114-38*y]
  const h=p.map(([x,y])=>x*c+y*s),top=Math.max(...h)
  const wins=p.filter((_,i)=>top-h[i]<1e-9)
  P(p.map(screen),green,blue)
  for(const [x,y] of [[72,0],[0,72],[91,91]])L(148-x,114+y,148+x,114-y,mute,1,'4 4')
  arrow(148,114,148+67*c,114-67*s,gold,2.4)
  C(148,114,3,gold)
  for(let i=0;i<6;i++){
   const [x,y]=screen(p[i]),col=top-h[i]<1e-9?gold:green
   C(x,y,5,col);T(x+p[i][0]*10,y-p[i][1]*10+6,i+1,col,16)
  }
  L(288,14,288,220,light)
  const list=wins.map(a=>p.indexOf(a)+1).join('、')
  T(454,34,wins.length>1?'两个角区的分界':'箭头所在的角区',green,17)
  T(454,79,'极值点 '+list+' 号',gold,20)
  T(454,114,wins.map(z=>'('+z.join(', ')+')').join('   '),ink,18)
  T(454,163,'最大投影  '+fix(top),ink,18)
  T(454,207,'橙点代表对应极点',mute,15)
  out=v+'°';state='极点编号 '+list+'，最大投影 '+fix(top)+'。'
 }else if(id==='xor'){
 const bits=v.toString(2).padStart(3,'0'),ones=bits.split('1').length-1,even=ones%2===0
 const sign=b=>b?'−1':'+1'
 for(let i=0;i<3;i++){
 let x=109+70*i,b=+bits[i]
 T(x,26,'ABC'[i],green)
 C(x,58,19,b?'#f6e8df':blue,b?gold:green);T(x,65,b,b?gold:green,21)
 T(x,125,'+1',ink,19);T(x,176,sign(b),b?gold:ink,19)
 if(i<2)for(let y of [125,176])T(x+35,y,'×',mute,17)
 }
 T(45,64,'坐标');T(45,125,'常值项');T(45,176,'符号项')
 L(15,90,366,90,light,1.5);L(288,38,288,191,light,1.5)
 T(328,64,'乘积',green);T(328,125,'+1',green,21);T(328,176,sign(!even),even?green:gold,21)
 L(386,19,386,215,light,1.5)
 T(502,48,'两项平均',green,17)
 T(473,105,even?'1 + 1':'1 − 1',ink,23);L(426,116,520,116,ink)
 T(473,144,'2',ink,22);T(560,124,'= '+Number(even),even?green:gold,25)
 T(502,196,'一的个数为'+(even?'偶数':'奇数'),even?green:gold,18)
 out=bits
 state='三元组为 '+bits.split('').join('、')+'，乘积分别为正一和'+(even?'正一':'负一')+'，平均得'+Number(even)+'。'
 }else if(id==='budget'){
 const a=Math.log2(1+3*v/256),b=1/3,t=1-b-a,ok=t>0
 const x=44,w=462,y=79,h=29,split=x+w*b,end=split+w*a,unit=x+w,slate='#466088',over='#9f3327'
 const bar=(u,r,col)=>{if(r>u)body+='<rect x="'+u+'" y="'+y+'" width="'+(r-u)+'" height="'+h+'" fill="'+col+'"/>'}
 let n=v,d=256;while(n&&n%2===0){n/=2;d/=2}
 out=n?n+'/'+d:'0'
 T(44,29,'相对误差 ε = '+out,ink,18,'start');T(571,29,'b = 1　q = 2',ink,18,'end')
 bar(x,split,slate);bar(split,Math.min(unit,end),gold);bar(end,unit,green);bar(unit,end,over)
 for(let [u,r,s] of [[x,split,'β'],[split,Math.min(unit,end),'α'],[end,unit,'θ']]){
 if(r-u>24)T((u+r)/2,y+21,s,'#fff',18)
 }
 for(let [pos,label] of [[x,'0'],[split,'1/3'],[unit,'1']]){
 T(pos,65,label,ink,16);L(pos,72,pos,114,ink,1.5)
 }
 if(!ok)for(let z=unit+5;z<end;z+=6)L(z,y+4,z,y+h-4,'#f6e8df',1.5)
 P([[end,114],[end-5,122],[end+5,122]],ink,ink)
 T(Math.min(end,538),144,ok?'已用 '+fix(a+b):'超限 '+fix(-t),ok?ink:over,16)
 for(let [p,name,amount,col] of [[105,'分母与整除','β = 1/3',slate],[310,'范数误差',v?'α ≈ '+fix(a):'α = 0',gold],[515,ok?'主项比例':'超限，定理不适用','θ ≈ '+(ok?'':'−')+fix(Math.abs(t)),ok?green:over]]){
 T(p,184,name,col,16);T(p,215,amount,col,21)
 }
 state='相对误差 '+out+'，β 为三分之一，α 约为 '+fix(a)+'，θ 约为 '+fix(t)+(ok?'。':'，超限。')
 }else if(id==='check'){
 const values=[1,2,2],known=[0,1,2].filter(i=>i!==v),name=i=>'abc'[i]
 const u=values[known[0]],w=values[known[1]],z=(5-(u+w)%5)%5
 const arrow=(x,y,X,Y,c)=>{
 let r=Math.hypot(X-x,Y-y),dx=(X-x)/r,dy=(Y-y)/r
 L(x,y,X-dx*6,Y-dy*6,c,2.2)
 P([[X,Y],[X-dx*9-dy*4,Y-dy*9+dx*4],[X-dx*9+dy*4,Y-dy*9-dx*4]],c,c)
 }
 T(66,26,'已知格点',green);T(203,26,'校验',ink);T(399,26,'待求格点',gold);T(543,26,'另两处校验',gold)
 for(let i=0;i<2;i++){
 const k=known[i],y=73+81*i
 P([[19,y-21],[113,y-21],[113,y+21],[19,y+21]],green,blue)
 T(66,y+6,name(k)+' 口   '+values[k],green,18)
 arrow(117,y,168,101+25*i,green)
 arrow(432,103+21*i,488,y,gold)
 T(543,y+6,name(k)+' 口   '+z,gold,18)
 }
 C(203,113.5,34,'#f3f6f2',ink);T(203,109,'和为零',ink,16);T(203,130,'模五',ink,15)
 arrow(242,113.5,363,113.5,gold)
 T(303,95,name(v)+' 口',gold,17);T(303,144,z,gold,23)
 P([[368,82],[430,82],[430,145],[368,145]],gold,'#f6e8df')
 T(399,121,z,gold,23)
 T(163,213,u+' + '+w+' + '+z+' ≡ 0   (mod 5)',ink,19)
 T(468,213,'把 '+z+' 复制至其余端口',gold,17)
 out=name(v)+' 口'
 state='已知两口为 '+u+' 和 '+w+'，求得 '+out+'为 '+z+'。'
 }else if(id==='rhombus'){
 let t=v*pi/180,u=Math.cos(t),w=Math.sin(t),a=94*u,b=94*w,x=148,y=117
 P([[x-a,y],[x,y-b],[x+a,y],[x,y+b]],ink,blue)
 L(x-a,y,x+a,y,gold,2.3);L(x,y-b,x,y+b,green,2.3)
 dot(x-a,y,'A',-13,5);dot(x+a,y,'C',13,5);dot(x,y-b,'B',0,-9);dot(x,y+b,'D',0,19)
 info(44,'半对角线 AC    '+fix(u),gold);info(79,'半对角线 BD    '+fix(w),green)
 info(144,'取整前的下界',ink,15);info(182,fix(7.5*10**u*3**w),gold,26);out=v+'°'
 }else if(id==='sunzi'){
 for(let i=0;i<3;i++){
 let m=[2,3,5][i],x=i*204+102,skip=[3,2,1][i],pts=[[x-54,52],[x+54,52],[x+54,160],[x-54,160]],col=[gold,green,'#4a618d'][i]
 P(pts,light);P(pts.filter((p,j)=>j!=skip),col,i===0?'#f6e8df':blue)
 pts.forEach(([u,w],j)=>{let label='ABCD'[j];C(u,w,4.5,skip===j?light:col);T(u+(u<x?-18:18),w+5,label,j===skip?mute:ink)})
 T(x,24,'除以 '+m+' 余 '+(v%m),col,17);T(x,204,'A、'+['B、C','B、D','C、D'][i],ink,15)
 }
 out=String(v)
 }else if(id==='triangle'){
 let y=193-1.57*v,h=(193-y)/220,m=Math.hypot(.5,h),r=h/(1+2*m)*220
 P([[50,193],[270,193],[160,y]],green,blue)
 if(r>.01)C(160,193-r,r,'none',gold)
 L(160,y,160,193,mute,1,'3 4')
 dot(50,193,'A',-12,15);dot(270,193,'B',12,15);dot(160,y,'C',0,-13,gold)
 T(160,216,'1');info(64,'二元共享指标',green,15);info(94,'AB = 1',ink,21)
 info(144,'加入 C 的增量',green,15);info(178,'AC − 1/2 = '+fix(m-.5),gold,20);out=fix(h)
 }else if(id==='heron'){
 let k=24,a=47,b=263,c=a+k*16/3,h=k*Math.sqrt(320)/3,Y=191,x=(a+b+c)/3,y=Y-h/3,ct=Math.cos(pi*v/180),st=Math.sin(pi*v/180)
 P([[a,Y],[b,Y],[c,Y-h]],green,blue);L(x-125*ct,y+125*st,x+125*ct,y-125*st,gold,2,'6 4')
 dot(a,Y,'A',-13,15);dot(b,Y,'B',12,15);dot(c,Y-h,'C',0,-12)
 T(90,113,'8');T(237,113,'7');T(156,213,'9')
 info(55,'已知线切中三角形',green,16);info(91,'A    5/12      B    4/12      C    3/12',ink,15)
 info(150,'单点侧',green,16);let sides=[[a,Y],[b,Y],[c,Y-h]].map(([u,w])=>Math.sign((u-x)*st+(w-y)*ct));info(185,'顶点 '+('ABC'[sides.indexOf(-Math.sign(sides.reduce((a,b)=>a+b,0)))]),gold,22);out=v+'°'
 }else if(id==='cuts'){
 let d=2**v
 for(let a=0;a<2;a++){
 let y=55+103*a
 L(34,y,286,y,mute,1.2);L(34+126*a,y,160+126*a,y,a?green:gold,4.5)
 for(let b=0;b<3;b++)dot(34+126*b,y,b,0,25)
 T(97,y-18,a?1:d,a?mute:gold);T(223,y-18,a?d:1,a?green:mute)
 }
 for(let j=0;j<2;j++)L(97+126*j,46,97+126*j,193,mute,1,'4 5')
 info(38,'对数秩的切割平均',green,15);L(343,57,343+2*Math.log2(d+1)*11.7,57,gold,6);info(87,fix(2*Math.log2(d+1)),gold)
 info(136,'谱规则给出的直和值',green,15);L(343,155,343+(v+2)*11.7,155,green,6);info(185,fix(v+2),green)
 out=v+' 位'
 }else if(id==='latin'){
 let a=v*pi/180,c=Math.cos(a),s=Math.sin(a),x=151,y=116,l=64
 P([[x-l,y+l],[x+l,y+l],[x+l,y-l],[x-l,y-l]],mute)
 L(x-l,y+l,x-l,y-l,gold,4);L(x+l,y+l,x+l,y-l,green,4)
 dot(x-l,y+l,'A',-15,16);dot(x+l,y+l,'B',15,16);dot(x+l,y-l,'C',15,-7);dot(x-l,y-l,'D',-15,-7)
 L(x-105*c,y+105*s,x+105*c,y-105*s,ink,1.4,'4 4')
 let X=460,p=l*s,u=X-l*c,w=X+l*c
 T(X,33,'两个投影区间',ink,16);L(340,120,581,120,mute,1)
 for(let [o,t,col,f] of [[u,83,gold,'AD'],[w,157,green,'BC']]){
 L(o-p,t,o+p,t,col,5);T(o,t+(t<120?-12:24),f,col,15)
 for(let z of [o-p,o+p])L(z,t,z,120,col,1.15,'3 4')
 }
 let J=Math.max(0,s-Math.abs(c)); if(J>1e-6)L(X-J*l,120,X+J*l,120,ink,7)
 T(X,213,'重叠长度  '+fix(J),ink,16);out=v+'°'
 }else if(id==='arc'){
 let a=v/100,b=Math.sqrt(4-a*a),x=54,y=204,l=87
 body+='<path d="M 54 30 A 174 174 0 0 1 228 204 L 259 204 L 259 9 L 54 9 Z" fill="'+blue+'"/>'
 body+='<path d="M 54 30 A 174 174 0 0 1 228 204" stroke="'+green+'" fill="none" stroke-width="2.6"/>'
 L(x,8,x,y);L(x,y,267,y);T(22,20,'σ');T(279,210,'ρ')
 for(let j=0;j<=2;j++){T(x+l*j,224,j,ink,13);if(j)T(40,y-l*j+5,j,ink,13)}
 L(x,y,x+l*a,y-l*b,gold,1.6);L(x+l*a,y,x+l*a,y-l*b,gold,1.4,'3 3');L(x,y-l*b,x+l*a,y-l*b,gold,1.4,'3 3');C(x+l*a,y-l*b,5,gold)
 T(110,174,'不可行',mute,14);T(224,54,'可行',green,14)
 info(50,'边界指数对',green);info(92,'ρ = '+fix(a),ink,22);info(130,'σ = '+fix(b),ink,22)
 info(188,'ρ² + σ² = 4',gold,24);out=a.toFixed(2)
 }else if(id==='rectangle'){
 for(let k of [0,1]){
 let x=157+305*k,y=108,w=71,z=87,a=k?0:112*v/100,b=k?112*v/100:0,col=k?green:gold
 P([[x-w,y-z],[x+w,y-z],[x+w,y+z],[x-w,y+z]],light)
 for(let i of [-1,1])for(let j of [-1,1]){
 let u=x+i*w,p=y+j*z
 L(u,p,x+i*a,y+j*b,col,1.8);dot(u,p,i>0?(j<0?'i':'j'):(j<0?'l':'k'),15*i,5)
 }
 L(x-a,y-b,x+a,y+b,col,2,'5 4')
 for(let j of [-1,1])C(x+j*a,y+j*b,4.6,col);T(x,224,k?'第二组    il  /  jk':'第一组    ij  /  kl',col,15)
 }
 out=fix(v/100)
 }else if(id==='slide'){
 let a=[40,189],b=[150,32],c=[290,189],x=40+2.5*v
 P([a,b,c],green,blue);P([a,b,[x,189]],gold,'#f3e4d9')
 dot(...a,'A',-12,17);dot(...b,'B',0,-12);dot(...c,'C',12,17);dot(x,189,'D',0,27,gold)
 let e=(x-40+Math.hypot(x-150,157)-Math.hypot(110,157))/500
 info(54,'取 AC 的长度为 1',green,15);info(88,'AD = '+fix(v/100),ink,20)
 info(145,'归一化增量',green,15);info(180,fix(e),gold,23);out=v+'%'
 }
 return {out,svg:'<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="'+art[id][4]+state+'" viewBox="0 0 620 234" font-family="PingFang SC,Microsoft YaHei,sans-serif">'+body+'</svg>'}
}
if(typeof module!=='undefined')module.exports={art,draw}
