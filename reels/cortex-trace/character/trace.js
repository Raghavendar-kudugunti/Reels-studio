// Trace character drawing functions, extracted from human.html (lines 89-176). LOOKS[1] = Look B "The lead" (chosen).
const INK="#26262E";
const LOOKS=[
 {id:"A",name:"Look A · The builder",note:"Side-swept dark fringe, round glasses, purple hoodie with a caret print. Reads as \"developer\" at a glance; the glasses double as a reaction (they slide down on a fail).",
  skin:"#F2C39B",skinS:"#E3A97E",hair:"#2E2522",hairS:"#4A3B34",top:"#7C5CFF",topS:"#6447E0",pants:"#2F3545",shoe:"#1E2028",hairStyle:"swoop",glasses:true,print:"caret"},
 {id:"B",name:"Look B · The lead",note:"Curly top bun, headphones around the neck, teal overshirt over a white tee. Warm and confident; the headphones lift on when she listens to the agent.",
  skin:"#C98B62",skinS:"#B07450",hair:"#1F1714",hairS:"#3B2B24",top:"#1F9E8F",topS:"#178074",pants:"#2E2A36",shoe:"#1E2028",hairStyle:"bun",glasses:false,phones:true,print:"tee"},
 {id:"C",name:"Look C · The founder",note:"Beanie and short beard, rolled-sleeve charcoal shirt with a lanyard badge. Calm and senior; good for the \"why it matters to your company\" beats.",
  skin:"#8D5A3B",skinS:"#764A30",hair:"#17110E",hairS:"#2F231D",top:"#3A3F4B",topS:"#2C3039",pants:"#4A3F35",shoe:"#1E2028",hairStyle:"beanie",glasses:false,badge:true,print:"none",hat:"#7C5CFF",hatS:"#6447E0"}
];
const FACES=[["neutral","Neutral"],["happy","Happy"],["thinking","Thinking"],["surprised","Surprised"],["worried","Worried"],["proud","Proud"]];
const POSES=[["idle","Idle"],["wave","Wave"],["point","Point"],["type","Typing"],["shrug","Shrug"],["thumbs","Thumbs up"]];
const S=(c)=>`stroke="${INK}" stroke-width="${c||3}" stroke-linejoin="round" stroke-linecap="round"`;

// ---------- face parts (head centred at 120,118) ----------
function face(L,e){
 const ex=[98,142],ey=126;let o="";
 // brows
 const brow={neutral:[0,0],happy:[-2,-2],thinking:[-6,2],surprised:[-8,-8],worried:[6,-6],proud:[2,-4]}[e];
 o+=ex.map((x,i)=>{const dy=brow[1]+(L.hairStyle==="beanie"?9:0),t=e==="worried"?(i?-6:6):e==="thinking"&&i?-5:e==="proud"&&!i?-3:0;
  return `<path d="M${x-10} ${ey-20+dy+t} L${x+10} ${ey-20+dy-t}" stroke="${L.hair}" stroke-width="6" stroke-linecap="round"/>`}).join("");
 // eyes
 if(e==="happy"||e==="proud")o+=ex.map(x=>`<path d="M${x-7} ${ey+2} Q${x} ${ey-7} ${x+7} ${ey+2}" fill="none" stroke="${INK}" stroke-width="4" stroke-linecap="round"/>`).join("");
 else{const ry=e==="surprised"?9:7,rx=e==="surprised"?6.5:5.5,dx=e==="thinking"?3:0,dy=e==="thinking"?-3:0;
  o+=ex.map(x=>`<ellipse cx="${x+dx}" cy="${ey+dy}" rx="${rx}" ry="${ry}" fill="${INK}"/><circle cx="${x+dx+2}" cy="${ey+dy-3}" r="1.8" fill="#fff"/>`).join("")}
 // nose
 o+=`<path d="M120 134 q4 5 -1 8" fill="none" stroke="${L.skinS}" stroke-width="3" stroke-linecap="round"/>`;
 // cheeks
 o+=`<ellipse cx="88" cy="146" rx="8" ry="4.5" fill="#E8836F" opacity=".28"/><ellipse cx="152" cy="146" rx="8" ry="4.5" fill="#E8836F" opacity=".28"/>`;
 // mouth
 const m={neutral:`<path d="M110 154 Q120 160 130 154" fill="none" ${S(3.2)}/>`,
  happy:`<path d="M106 151 Q120 151 134 151 Q131 168 120 168 Q109 168 106 151 Z" fill="#7A2F2F" ${S(3)}/><path d="M111 162 Q120 158 129 162 Q125 167 120 167 Q115 167 111 162Z" fill="#E8836F"/>`,
  thinking:`<path d="M112 157 L128 154" fill="none" ${S(3.2)}/>`,
  surprised:`<ellipse cx="120" cy="158" rx="6" ry="7.5" fill="#7A2F2F" ${S(3)}/>`,
  worried:`<path d="M108 158 q4 -5 8 0 t8 0 t8 0" fill="none" ${S(3.2)}/>`,
  proud:`<path d="M108 152 Q122 164 134 150" fill="none" ${S(3.4)}/>`}[e];
 if(L.hairStyle==="beanie")o+=`<ellipse cx="120" cy="158" rx="17" ry="10" fill="${L.skin}"/>`; // lips show through the beard
 o+=m;
 if(L.glasses)o+=ex.map(x=>`<circle cx="${x}" cy="126" r="14" fill="#fff" fill-opacity=".12" ${S(3)}/>`).join("")+`<path d="M112 125 Q120 121 128 125" fill="none" ${S(3)}/><path d="M84 124 L66 120 M156 124 L174 120" ${S(3)}/>`;
 return o;
}
function hairBack(L){
 if(L.hairStyle==="bun")return `<path d="M62 122 Q58 160 70 176 L82 170 Q74 150 76 128 Z" fill="${L.hair}" ${S()}/><path d="M178 122 Q182 160 170 176 L158 170 Q166 150 164 128 Z" fill="${L.hair}" ${S()}/>`;
 return "";
}
function hairFront(L){
 if(L.hairStyle==="swoop")return `<path d="M60 124 Q54 70 104 58 Q150 48 176 76 Q188 92 182 122 Q176 104 166 96 Q150 104 122 100 Q92 98 76 92 Q66 104 60 124 Z" fill="${L.hair}" ${S()}/><path d="M78 92 Q112 70 168 94" fill="none" stroke="${L.hairS}" stroke-width="4" stroke-linecap="round"/><path d="M96 66 Q130 58 160 72" fill="none" stroke="${L.hairS}" stroke-width="4" stroke-linecap="round"/>`;
 if(L.hairStyle==="bun"){let curls="";for(let i=0;i<9;i++){const a=Math.PI*(1.05+i*.11),x=120+64*Math.cos(a)*.98,y=114+58*Math.sin(a)*.9;curls+=`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="13" fill="${L.hair}" ${S(2.5)}/>`}
  return `<circle cx="120" cy="40" r="24" fill="${L.hair}" ${S()}/><circle cx="112" cy="34" r="6" fill="${L.hairS}"/><circle cx="128" cy="44" r="5" fill="${L.hairS}"/><path d="M62 118 Q60 66 120 60 Q180 66 178 118 Q168 96 120 92 Q72 96 62 118 Z" fill="${L.hair}" ${S()}/>`+curls}
 if(L.hairStyle==="beanie")return `<path d="M62 112 Q62 50 120 48 Q178 50 178 112 Z" fill="${L.hat}" ${S()}/><path d="M58 98 Q120 84 182 98 L182 116 Q120 102 58 116 Z" fill="${L.hatS}" ${S()}/><circle cx="120" cy="44" r="9" fill="${L.hat}" ${S()}/>`+[0,1,2,3,4,5].map(i=>`<path d="M${80+i*16} 64 L${80+i*16} 92" stroke="${L.hatS}" stroke-width="3" opacity=".7"/>`).join("");
 return "";
}
function beard(L){return L.hairStyle==="beanie"?`<path d="M70 140 Q74 182 120 186 Q166 182 170 140 Q160 158 146 160 Q132 150 120 152 Q108 150 94 160 Q80 158 70 140 Z" fill="${L.hair}" ${S(2.5)}/><path d="M110 156 Q120 152 130 156" fill="none" stroke="${L.hairS}" stroke-width="4" stroke-linecap="round"/>`:""}
function head(L,e){
 return `${hairBack(L)}<circle cx="61" cy="130" r="11" fill="${L.skin}" ${S()}/><circle cx="179" cy="130" r="11" fill="${L.skin}" ${S()}/>`+
 `<ellipse cx="120" cy="120" rx="60" ry="62" fill="${L.skin}" ${S()}/><path d="M76 160 Q120 192 164 160 Q150 178 120 181 Q90 178 76 160 Z" fill="${L.skinS}" opacity=".35"/>`+
 beard(L)+face(L,e)+hairFront(L);
}

// ---------- body ----------
const SH={l:[78,206],r:[162,206]};
const ARMS={idle:[[70,262],[170,262]],wave:[[70,262],[196,128]],point:[[70,262],[222,178]],type:[[100,250],[140,250]],shrug:[[40,196],[200,196]],thumbs:[[70,262],[150,228]]};
function arm(L,from,to,side,pose){
 const mid=[(from[0]+to[0])/2+(side==="l"?-10:10),(from[1]+to[1])/2+(pose==="shrug"?16:0)];
 const p=`M${from[0]} ${from[1]} Q${mid[0]} ${mid[1]} ${to[0]} ${to[1]}`;
 let hand=`<circle cx="${to[0]}" cy="${to[1]}" r="11" fill="${L.skin}" ${S()}/>`;
 if(side==="r"&&pose==="wave")hand=`<g transform="translate(${to[0]} ${to[1]})"><rect x="-11" y="-12" width="22" height="22" rx="9" fill="${L.skin}" ${S()}/>`+[-8,-3,2,7].map(x=>`<rect x="${x-2.5}" y="-24" width="6" height="14" rx="3" fill="${L.skin}" ${S(2.5)}/>`).join("")+`<rect x="9" y="-6" width="12" height="6" rx="3" fill="${L.skin}" ${S(2.5)}/></g>`;
 if(side==="r"&&pose==="point")hand=`<g transform="translate(${to[0]} ${to[1]})"><circle r="11" fill="${L.skin}" ${S()}/><rect x="6" y="-4" width="20" height="7" rx="3.5" fill="${L.skin}" ${S(2.5)}/></g>`;
 if(side==="r"&&pose==="thumbs")hand=`<g transform="translate(${to[0]} ${to[1]})"><rect x="-11" y="-9" width="22" height="20" rx="8" fill="${L.skin}" ${S()}/><rect x="-6" y="-26" width="8" height="20" rx="4" fill="${L.skin}" ${S(2.5)}/></g>`;
 if(pose==="shrug")hand=`<g transform="translate(${to[0]} ${to[1]})"><ellipse rx="13" ry="9" fill="${L.skin}" ${S()}/></g>`;
 return `<path d="${p}" stroke="${INK}" stroke-width="25" fill="none" stroke-linecap="round"/><path d="${p}" stroke="${L.top}" stroke-width="19" fill="none" stroke-linecap="round"/>${hand}`;
}
function body(L,pose){
 let o=`<ellipse cx="120" cy="322" rx="62" ry="8" fill="#000" opacity=".12"/>`;
 o+=`<rect x="97" y="270" width="21" height="46" rx="8" fill="${L.pants}" ${S()}/><rect x="122" y="270" width="21" height="46" rx="8" fill="${L.pants}" ${S()}/>`;
 o+=`<ellipse cx="104" cy="317" rx="17" ry="8" fill="${L.shoe}" ${S()}/><ellipse cx="136" cy="317" rx="17" ry="8" fill="${L.shoe}" ${S()}/>`;
 o+=`<path d="M76 204 Q120 188 164 204 Q172 240 166 282 Q120 292 74 282 Q68 240 76 204 Z" fill="${L.top}" ${S()}/><path d="M74 270 Q120 280 166 270 L166 282 Q120 292 74 282 Z" fill="${L.topS}"/>`;
 if(L.print==="caret")o+=`<text x="104" y="250" font-family="JetBrains Mono,monospace" font-weight="700" font-size="22" fill="#fff">&gt;_</text><path d="M112 200 L114 226 M128 200 L126 226" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/>`;
 if(L.print==="tee")o+=`<path d="M104 200 L120 236 L136 200 Z" fill="#F4F2EE" ${S(2.5)}/><path d="M98 202 L106 282 M142 202 L134 282" stroke="${L.topS}" stroke-width="3"/>`;
 if(L.badge)o+=`<path d="M102 200 L116 238 M138 200 L124 238" stroke="#7C5CFF" stroke-width="3"/><rect x="108" y="236" width="24" height="30" rx="4" fill="#fff" ${S(2.5)}/><rect x="113" y="243" width="14" height="4" rx="2" fill="#7C5CFF"/><rect x="113" y="251" width="10" height="3" rx="1.5" fill="#C9C3D6"/>`;
 o+=`<rect x="110" y="176" width="20" height="22" fill="${L.skin}" ${S()}/>`;
 if(L.phones)o+=`<path d="M86 196 Q120 222 154 196" fill="none" stroke="#2A2A33" stroke-width="7"/><rect x="76" y="186" width="16" height="22" rx="7" fill="#2A2A33"/><rect x="148" y="186" width="16" height="22" rx="7" fill="#2A2A33"/>`;
 const [l,r]=ARMS[pose];
 let arms=arm(L,SH.l,l,"l",pose)+arm(L,SH.r,r,"r",pose);
 if(pose==="type")arms=`<g>${arms}</g><g><rect x="78" y="238" width="84" height="8" rx="3" fill="#C9CDD6" ${S(2.5)}/><path d="M86 238 L94 206 L146 206 L154 238 Z" fill="#E4E6EC" ${S(2.5)}/><circle cx="120" cy="222" r="5" fill="#7C5CFF"/></g>`;
 return o+arms;
}
function figure(L,e,pose,vb){return `<svg viewBox="${vb||"0 0 240 330"}" role="img" aria-label="${L.name}, ${e}, ${pose}">${body(L,pose)}${head(L,e)}</svg>`}
function headOnly(L,e){return `<svg viewBox="40 14 160 190" aria-hidden="true">${head(L,e)}</svg>`}
