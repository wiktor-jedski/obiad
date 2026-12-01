<svelte:options namespace="svg" />
<script lang="ts">
  import { burner, wok, bowl } from './KitchenWok.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { oilBottle, thermometer, steam } from './ChickenCouscousTools.svelte';
  import { plate } from './PierogiFood.svelte';
  import { timer } from './PadThai.svelte';
  import { stirrer, crumbs } from './ChickenFriedRiceFood.svelte';
  import { jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { food, bite, type Bite, type Kind } from './StirFriedChickenWithChilliesBasilFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const tau=Math.PI*2, rim=39, leftLip=105, rightLip=208, sourceY=67;
  const centres=[-44,-2,46], bowlXs=[63,157,251], colours=['#b67839','#493027','#f7eedc'];
  const dropXs=[120,161,139,170,128,157];
  const sugar=Array.from({length:15},(_,i)=>({x:Math.cos(i*2.4)*Math.sqrt(i+.5)*3.06,y:Math.sin(i*2.4)*Math.sqrt(i+.5)*1.13}));
  const reservedX=leftLip-rim;
  const bowlOffset=$derived(step===8?-109*(1-ease(p,.005,.12)):0);
  const liftTime=$derived(3*part(p,.12,.95));
  const group=$derived(Math.min(2,Math.floor(liftTime)));
  const spoonPhase=$derived(liftTime-group);
  const addOil=$derived(part(p,.30,.71));
  const swirl=$derived(step===9?part(p,.70,.955):0);
  const oilWave=$derived(Math.sin(tau*swirl));
  const measured=$derived(step===12?6*part(p,.015,.965):step>12?6:0);
  const turn=$derived(step===7?part(p,.33,.94):step===10?part(p,.38,.94):step===13?part(p,.025,.71):step===14?part(p,.235,.50):0);
  const toss=$derived(step===13?part(p,.13,.69):0);
  const air=$derived(Math.sin(tau*toss)**2);
  const tossWave=$derived(Math.sin(tau*2*toss));
  const moving=$derived(step===14?ease(p,.49,.665):0);
  const tilt=$derived(step===14?-29*ease(p,.61,.725):7*tossWave+6*oilWave);
  const radians=$derived(tilt*Math.PI/180);
  const size=$derived(mix(1,.68,moving));
  const leave=$derived(step===14?ease(p,.875,.98):0);
  const panX=$derived(step===14?mix(50,157,moving)+94*size*Math.cos(radians)+205*leave:144+7*tossWave+6*oilWave);
  const panY=$derived(step===14?mix(120,91,moving)+94*size*Math.sin(radians)-37*leave:120-11*air-6*Math.sin(Math.PI*swirl));
  const plateY=$derived(mix(232,142,moving));
  const browned=$derived(step===7?ease(turn,.08,.91):1);
  const golden=$derived(step===10?ease(turn,.08,.90):step>10?1:0);
  const dissolved=$derived(step===13?ease(turn,.055,.62):step>13?1:0);
  const wilt=$derived(step===14?ease(turn,.08,.84):0);
  const oil=$derived(step===7?1-.78*browned:step===8?.22:step===9?.22+.78*ease(addOil,.18,.72):step===10?1-.6*golden:step<14?.4-.18*dissolved:.22*(1-ease(p,.685,.843)));

  function load(kind:Kind){
    if(kind==='chicken')return step===7?part(p,.012,.345):step===11?part(p,.018,.48):1;
    if(kind==='garlic'||kind==='shallot')return step===10?part(p,.014,.39):1;
    if(kind==='chilli')return step===11?part(p,.43,.915):1;
    return step===14?part(p,.008,.24):1;
  }
  function exists(k:Kind){return k==='chicken'||((k==='garlic'||k==='shallot')&&step>=10)||(k==='chilli'&&step>=11)||(k==='basil'&&step===14);}
  function sourceSide(k:Kind){return k==='chicken'||k==='basil'?1:-1;}
  function doseAmount(i:number){return ease(measured-i,.52,.76);}
  function gloss(s:Bite){
    if(step<12)return 0;
    const spot=(i:number)=>doseAmount(i)*Math.max(0,1-Math.abs(144+s.x-dropXs[i])/36);
    return mix(.15*(spot(0)+spot(1))+.4*(spot(2)+spot(3)),1,dissolved);
  }
  function sourcePoint(s:Bite){return {x:reservedX+rim*.76*s.x/73,y:sourceY+rim*.22*s.y/16};}
  function scoop(f:number,g:number){
    const across=ease(f,.32,.64), dump=ease(f,.65,.79);
    return {x:mix(144+centres[g],reservedX,across),y:mix(120,sourceY-13,across)-18*Math.sin(Math.PI*across),dump};
  }
  function putAside(s:Bite){
    const batch=Math.floor(s.i/4), f=part(liftTime-batch), gather=ease(f,.10,.29);
    const tool=scoop(f,batch), dest=sourcePoint(s);
    const x=mix(144+s.x,tool.x+(s.i%2?7:-7),gather);
    const y=mix(120+s.y,tool.y-3+(s.i%4<2?-2:2),gather);
    return `translate(${mix(x,dest.x,tool.dump)} ${mix(y,dest.y,tool.dump**2)}) rotate(${s.angle-15*Math.sin(Math.PI*tool.dump)}) scale(${s.size*mix(1,.63,ease(f,.32,.79))})`;
  }
  function position(s:Bite){
    if(s.kind==='chicken' && step===8)return putAside(s);
    if(s.kind==='chicken' && (step===9||step===10)){
      const a=sourcePoint(s);return `translate(${a.x} ${a.y}) rotate(${s.angle}) scale(${s.size*.63})`;
    }
    const angle=tau*2*turn+.18*Math.sin(tau*turn+s.i)*Math.sin(Math.PI*turn);
    const x=s.x*Math.cos(angle)-4.5*s.y*Math.sin(angle), y=s.y*Math.cos(angle)+s.x/4.5*Math.sin(angle);
    const release=.704+.073*s.order;
    const slide=step===14?ease(p,release-.052,release):0;
    const fall=step===14?part(p,release,release+.093):0;
    const dx=mix(x+air*6,-94,slide)*size, dy=(y-air*(13+5*(s.i%3)))*(1-slide)*size;
    let tx=panX+dx*Math.cos(radians)-dy*Math.sin(radians), ty=panY+dx*Math.sin(radians)+dy*Math.cos(radians);
    tx=mix(tx,160+s.x*1.16,fall);ty=mix(ty,plateY-2+s.y*1.22,fall**2);
    let zoom=mix(size,1.14,fall), rotation=s.angle+19*Math.sin(angle)+air*(s.i%2?35:-32)+tilt*(1-fall);
    const t=load(s.kind);
    if(t<1){
      const side=sourceSide(s.kind), drop=.24+.36*s.order, slip=ease(t,drop-.17,drop), land=part(t,drop,drop+.19);
      const a=side*ease(t,.04,.24)*35*Math.PI/180, ox=(-side*rim+rim*.76*s.x/73)*(1-slip), oy=rim*.22*s.y/16*(1-slip);
      tx=mix((side===1?leftLip:rightLip)+ox*Math.cos(a)-oy*Math.sin(a),tx,land);
      ty=mix(sourceY+oy*Math.cos(a)+ox*Math.sin(a),ty,land**2);
      rotation+=side*35*ease(t,.04,.24)*(1-land);zoom*=mix(.63,1,land);
    }
    return `translate(${tx} ${ty}) rotate(${rotation}) scale(${s.size*zoom})`;
  }
</script>

{#snippet source(side:number,t:number,offset=0)}
  {#if t<1}<g transform="translate({(side===1?leftLip:rightLip)+offset} {sourceY}) scale({side} 1)" opacity={1-ease(t,.81,1)} style:filter={step===7?'hue-rotate(185deg)':undefined}><g transform={tipPose(t,0,0,rim,30)}>{@render bowl()}</g></g>{/if}
{/snippet}

{#snippet liftingSpoon()}
  {@const pos=scoop(spoonPhase,group)}
  {@const reset=ease(spoonPhase,.80,1)}
  {@const down=ease(spoonPhase,.01,.095)}
  {@const x=mix(pos.x,144+centres[Math.min(2,group+1)],reset)}
  {@const y=mix(pos.y+4,98,reset)-22*(1-down)-20*Math.sin(Math.PI*reset)}
  {#if liftTime>0 && liftTime<3}
    <g transform="translate({x} {y}) rotate({(28*ease(spoonPhase,.29,.49)+12*pos.dump)*(1-reset)}) scale(1.02)" opacity={ease(liftTime,0,.06)-ease(liftTime,2.81,3)}>{@render slotted()}</g>
    {#if spoonPhase>.34 && spoonPhase<.62}
      {#each [-7,6] as d,i (d)}
        {@const drop=((spoonPhase-.34)*7+i*.41)%1}
        <ellipse cx={x+d} cy={y+7+drop*14} rx="1.05" ry="1.8" fill="#d3ac61" stroke="none" opacity={1-drop}/>
      {/each}
    {/if}
  {/if}
{/snippet}

{#snippet seasoningDishes()}
  {#each bowlXs as x,i (x)}
    {@const taken=(ease(measured-2*i,.09,.22)+ease(measured-2*i-1,.09,.22))/2}
    <g transform="translate({x} 60) scale(.94)">
      {@render bowl(i===2?'':colours[i],1-taken)}
      {#if i===2 && taken<1}<g transform="scale({1-.4*taken} {1-taken})">
        <path d="M-24 0Q-16 -5 -8 -6Q0 -10 8 -6Q16 -6 24 0Q18 6 -1 5Q-16 5 -24 0Z" fill="#f5ebd7" stroke="#cdbb98" stroke-width="1"/>
        {#each sugar as g,j (j)}<circle cx={g.x*1.5} cy={g.y-1.6} r=".8" fill={j%3?'#fff9e8':'#d7c6a9'} stroke="none"/>{/each}
      </g>{/if}
      {#if i===0}<path d="M-5 12q5 -7 12 -1q-7 6 -12 1l-5 3v-6Z" fill="#dfdbc0" stroke="none"/>
      {:else if i===1}<path d="M-8 16q0 -9 15 -9q0 8 -15 9Z" fill="#cdc39c" stroke="none"/><path d="m-5 13 1 -2m3 1 1 -2m2 0 1 -1" stroke="#7c876f" stroke-width="1.4"/>{/if}
    </g>
  {/each}
{/snippet}

{#snippet measureSpoon()}
  {@const k=Math.min(5,Math.floor(measured))}
  {@const f=measured-k}
  {@const dish=Math.floor(k/2)}
  {@const carry=ease(f,.22,.46)}
  {@const back=ease(f,.79,1)}
  {@const tilt=ease(f,.47,.54)-ease(f,.72,.81)}
  {@const x=mix(mix(bowlXs[dish],dropXs[k]+9,carry),bowlXs[Math.floor(Math.min(5,k+1)/2)],back)}
  {@const y=mix(mix(59,76,carry)-17*Math.sin(Math.PI*carry),49,back)-10*(1-ease(f,0,.09))}
  {@const level=ease(f,.09,.22)-ease(f,.52,.72)}
  {@const size=dish===0?.85:.64}
  {#if measured<6}
    <g transform="translate({x} {y}) rotate({-32*tilt}) scale({size})" opacity={1-ease(measured,5.80,6)}>
      {@render spoon()}
      {#if level>0}<g transform="rotate(-21) scale(1 {level})"><ellipse cy="-1.1" rx="11.7" ry={dish===2?5:3.7} fill={colours[dish]} stroke="none"/>
        {#if dish===2}{#each sugar as g,j (j)}<circle cx={g.x*.74} cy={g.y*.66-1} r=".7" fill={j%2?'#fffdf2':'#c8b994'} stroke="none"/>{/each}{/if}</g>{/if}
    </g>
    {#if dish<2}{@render jet(f,.515,.72,x-(dish===0?8:6),y+size*9,dropXs[k],120,colours[dish],dish===0?3.5:2.6)}
    {:else}{#each sugar as g,j (j)}
      {@const fall=part(f,.515+j*.007,.605+j*.007)}
      {#if fall>0 && fall<1}<rect x={mix(x-6+.2*g.x,dropXs[k]+g.x,fall)} y={mix(y+6,119+g.y,fall**2)} width="2" height="1.6" rx=".4" fill="#fff4da" stroke="none"/>{/if}
    {/each}{/if}
  {/if}
{/snippet}

{#snippet seasoningOnFood()}
  {#each [4,5] as k (k)}{#each sugar as g,j (j)}
    {@const land=ease(measured-k,.602+j*.007,.625+j*.007)}
    {#if land>0}<rect x={dropXs[k]+g.x} y={119+g.y} width="1.95" height="1.45" rx=".5" fill="#fff3d4" stroke="#dcc39b" stroke-width=".35" opacity={land*(1-dissolved)}/>{/if}
  {/each}{/each}
{/snippet}

{#if moving<1}<g transform="translate({-125*moving} 0)" opacity={1-moving}>
  {@render burner(step===8?1-ease(p,.01,.12):step===9?ease(p,.025,.26):step===14?1-ease(p,.465,.52):1)}
</g>{/if}
{#if moving>0}<g transform="translate(160 {plateY}) scale(1.59 1.56)">{@render plate()}
  {#if p>.79}<ellipse rx={48*ease(p,.79,.875)} ry={11*ease(p,.79,.875)} fill="#925435" fill-opacity=".64" stroke="none"/>{/if}
</g>{/if}
{#if leave<1}<g transform="translate({panX} {panY}) rotate({tilt}) scale({size})" opacity={1-leave}>
  {@render wok(oil)}{@render crumbs(browned*(1-.80*dissolved))}
  {#if step===12||step===13}{#each dropXs.slice(0,4) as x,k (k)}
    {@const puddle=doseAmount(k)*(1-dissolved)}
    {#if puddle>0}<g transform="translate({x-144} 0) scale({Math.sqrt(puddle)})"><ellipse rx={k<2?25:18} ry={k<2?5.1:4.2} fill={colours[Math.floor(k/2)]} stroke="none" opacity=".8"/><path d="M-10 -.5q3 -1.5 6 -1.2" stroke="#d7a163" fill="none" stroke-width="1"/></g>{/if}
  {/each}{/if}
</g>{/if}

{#if step===7}{@render source(1,load('chicken'))}
{:else if step===8||step===9||step===10}{@render source(1,0,bowlOffset)}
{:else if step===11}{@render source(1,load('chicken'))}
{:else if step===14}{@render source(1,load('basil'))}{/if}
{#if step===10}{@render source(-1,load('garlic'))}{:else if step===11}{@render source(-1,load('chilli'))}{/if}
{#if step===12}{@render seasoningDishes()}{/if}
{#if step===8}{@render liftingSpoon()}{/if}
{#each food as s (`${s.kind}${s.i}`)}{#if exists(s.kind)}
  <g transform={position(s)}>{@render bite(s,s.kind==='chicken'?browned:golden,gloss(s),wilt)}</g>
{/if}{/each}
{#if step===9 && p>=.30 && addOil<1}{@render oilBottle(addOil*.31)}{/if}
{#if step===12 || (step===13 && dissolved<1)}<g opacity={1-dissolved}>{@render seasoningOnFood()}</g>{/if}
{#if step===12}{@render measureSpoon()}{/if}
{#if turn>0 && turn<1}
  {@const phase=turn*2*tau}
  {@render stirrer(turn,panX+45*Math.cos(phase),panY+10*Math.sin(phase)-6*air,7+14*Math.sin(phase))}
{/if}
{#if step===7||step===10||step===13}
  {@const clock=step===13?ease(p,.02,.08):ease(turn,.015,.14)}
  <g transform="translate({step===10?88:0} 0)" opacity={clock}>{@render timer(step===10?'3 min':'8–10 min',turn)}</g>
{/if}
{#if step===13}{@render thermometer(.68+.32*part(p,.72,.975),'74°C')}{/if}
{#if step===14 && p>.855}<g opacity={.75*ease(p,.855,.94)}>{@render steam(158,plateY-17,p)}</g>{/if}

