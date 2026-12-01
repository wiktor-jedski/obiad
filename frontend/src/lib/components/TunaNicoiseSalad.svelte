<svelte:options namespace="svg" />

<script lang="ts">
  import { board, bowl, sieve, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { beat } from './PancakeBatter.svelte';
  import { season } from './LiegeoiseSaladFood.svelte';
  import { caper } from './SpaghettiAllaPuttanescaFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { yolks, eggFace, tomatoBit, vinaigrette, dressingBits, saladBit, batches } from './TunaNicoiseFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const cx=160, cy=128;
  const sources=[40,113,192,270];
  const order=[1,3,2,0];
  const dressingX=(x:number)=>cx+84*x;
  const dressingY=(y:number)=>cy+13*y;
  const destX=(k:number)=>cx+[-39,-3,40,7][k];
  const carrierX=(k:number,t:number)=>mix(sources[k],destX(k)-28,ease(t,0,.24));
  const carrierY=(t:number)=>mix(54,73,ease(t,0,.26))-91*ease(t,.78,1);
</script>

{#snippet dish(x=cx,y=cy)}<g transform="translate({x} {y}) scale(1.47 1.12)">{@render bowl()}</g>{/snippet}
{#snippet speck(i:number)}
  {#if i%3===0}<g transform="scale(.60)">{@render caper()}</g>{:else}{@render tomatoBit(i)}{/if}
{/snippet}

{#snippet dressing()}
  {@const olive=ease(p,.025,.14)}
  {@const wine=ease(p,.207,.277)}
  {@const whisk=part(p,.55,.84)}
  {@const blended=ease(whisk,.12,.87)}
  {@const turn=2*Math.PI*whisk}
  {@render dish()}
  <g transform="translate({cx} {cy}) scale(1.27 1.04)">{@render vinaigrette(olive,blended)}</g>
  {#if wine>0 && blended<1}<g opacity={1-blended}><ellipse cx={176+11*Math.sin(2*turn)*(1-blended)} cy="128" rx={26*Math.sqrt(wine)} ry={7*Math.sqrt(wine)} fill="#934e50" stroke="#794747" stroke-width="1.2"/>
    <path d="M169 124 q8 -1.6 14 .2" fill="none" stroke="#c3817b" opacity={wine} stroke-width="1.6"/></g>{/if}
  {#if p<.18}<g transform="translate(0 8)">{@render oilBottle(.30*part(p,0,.18))}</g>{/if}
  {#if p>=.16 && p<.32}
    {@const tip=ease(p,.203,.27)}
    {@const leave=ease(p,.27,.32)}
    <g transform="translate({183+45*leave} {74-26*leave}) rotate({-2+62*tip}) scale(.83)" opacity={ease(p,.16,.185)*(1-leave)}>{@render spoon()}
      <ellipse cx="-.5" cy="1" rx={10.8*(1-tip)} ry={4.5*(1-tip)} fill="#97545a" stroke="none"/></g>
    {#if tip>0 && tip<1}<path d="M178 78 Q175 90 177 {mix(78,128,ease(p,.203,.223))}" stroke="#985559" stroke-width={3.8*(1-ease(p,.252,.27))} fill="none"/>{/if}
  {/if}
  {#each [0,1] as kind (kind)}
    {@const t=part(p,.28+kind*.14,.44+kind*.14)}
    {@const tip=ease(t,.04,.32)}
    {@const out=ease(t,.76,1)}
    {@const x=kind?185:135}
    {@const a=(kind?-1:1)*38*tip*Math.PI/180}
    {#if t>0 && t<1}
      <g transform="translate({x+(kind?1:-1)*82*out} {70-38*out}) rotate({a*180/Math.PI})" opacity={ease(t,0,.12)*(1-out)}>
        {#if kind===0}<g transform="scale(.49) translate(-60 0)">{@render sieve()}</g>
        {:else}<g transform="scale(.31 .34) translate(-29 -119)">{@render board()}</g>{/if}
      </g>
    {/if}
    {#each dressingBits as b (b.i)}
      {#if (b.i%3===0?0:1)===kind && t>0}
        {@const at=.30+.22*(1+(kind?b.x:-b.x))}
        {@const slide=1-ease(t,at-.19,at)}
        {@const drop=part(t,at,at+.20)}
        {@const dx=(kind?34+22*b.x:-29+18*b.x)*slide}
        {@const dy=4*b.y*slide}
        {@const swirl=Math.sin(turn)*.32}
        {@const endX=mix(x+17*b.x,dressingX(b.x*Math.cos(swirl)-b.y*Math.sin(swirl)),blended)}
        {@const endY=mix(cy+5*b.y,dressingY(b.y*Math.cos(swirl)+b.x*Math.sin(swirl)),blended)}
        <g transform="translate({mix(x+dx*Math.cos(a)-dy*Math.sin(a),endX,drop)} {mix(70+dx*Math.sin(a)+dy*Math.cos(a),endY,drop*drop)}) rotate({b.angle+21*Math.sin(turn)})" opacity={ease(t,0,.12)}>{@render speck(b.i)}</g>
      {/if}
    {/each}
  {/each}
  {#if whisk>0 && whisk<1}
    <path d="M102 129 Q123 {119+4*Math.sin(turn*4)} 161 124 T215 126 M159 136 q19 2 36 -1" fill="none" stroke="#e9c78c" stroke-width="1.8" opacity={Math.sin(whisk*Math.PI)}/>
    {@render beat(160,126,whisk)}
  {/if}
  {@render season(part(p,.80,.918),146,128)}{@render season(part(p,.87,.99),173,128,true)}
{/snippet}

{#snippet carrier(k:number,t:number)}
  {@const away=ease(t,.78,1)}
  {#if away<1}
    <g transform="translate({carrierX(k,t)} {carrierY(t)}) rotate({34*ease(t,.08,.28)})" opacity={1-away}>
      {#if k===0}<g transform="scale(.25 .31) translate(-160 -117)">{@render board()}</g>
      {:else if k===1}<g transform="scale(.47 .52)">{@render bowl()}</g>
      {:else if k===2}<g transform="scale(.41 .45)">{@render sieve()}</g>
      {:else}<g transform="scale(.31 .40) translate(-160 -111)">{@render tray()}</g>{/if}
    </g>
  {/if}
{/snippet}

{#snippet assemble()}
  {@const toss=part(p,.72,.965)}
  {@const fold=ease(toss,.05,.93)}
  {@const wave=Math.sin(toss*4*Math.PI)*Math.sin(toss*Math.PI)}
  {@render dish(cx+3*wave,cy-2*Math.abs(wave))}
  <g transform="translate({cx+3*wave} {cy-2*Math.abs(wave)}) scale(1.27 1.04)">{@render vinaigrette(1,1)}</g>
  {#each dressingBits as b (b.i)}<g transform="translate({dressingX(b.x)} {dressingY(b.y)}) rotate({b.angle})">{@render speck(b.i)}</g>{/each}
  {#each order as k (k)}
    {@const t=part(p,.022+k*.17,.21+k*.17)}
    {@const a=34*ease(t,.08,.28)*Math.PI/180}
    {@render carrier(k,t)}
    {#each batches[k] as v (v.i)}
      {@const at=.29+.18*(1-v.x)}
      {@const slide=ease(t,at-.18,at)}
      {@const drop=part(t,at,at+.23)}
      {@const dx=mix(v.x*23,26,slide)}
      {@const dy=v.y*4*(1-slide)}
      {@const gx=mix(v.groupX,v.u,fold)}
      {@const gy=mix(v.groupY,v.v,fold)}
      {@const hop=Math.sin(Math.PI*toss)*Math.max(0,Math.sin(toss*4*Math.PI+gx*.72))}
      <g transform="translate({mix(carrierX(k,t)+dx*Math.cos(a)-dy*Math.sin(a),cx+83*gx+4*wave+5*gx*hop,drop)} {mix(carrierY(t)+dx*Math.sin(a)+dy*Math.cos(a),cy+17*gy-6-21*hop,drop*drop)}) rotate({v.angle+18*hop+34*(1-drop)*ease(t,.08,.28)}) scale({mix(.49,1,drop)})">{@render saladBit(v.kind,v.i)}</g>
    {/each}
  {/each}
  {#each dressingBits as b (b.i)}<g opacity={fold} transform="translate({dressingX(b.x)+3*wave} {cy+15*b.y-7-8*Math.abs(wave)}) rotate({b.angle}) scale(.82)">{@render speck(b.i)}</g>{/each}
  {#if p>.70 && p<.99}
    {@const reach=ease(p,.70,.76)-ease(p,.94,.99)}
    <g transform="translate({164+50*Math.cos(4*Math.PI*toss)} {cy-7+7*Math.sin(4*Math.PI*toss)-43*(1-reach)}) scale(.85)" opacity={reach}>{@render tongs(.48+.41*Math.cos(4*Math.PI*toss))}</g>
  {/if}
{/snippet}

{#snippet serve()}
  {@const setup=ease(p,0,.165)}
  {@const tilt=ease(p,.15,.29)}
  {@const away=ease(p,.44,.55)}
  {@const s=1-.43*setup}
  {@const x=cx-88*setup-164*away}
  {@const y=cy-73*setup-24*away}
  {@const a=37*tilt*Math.PI/180}
  {@const plateY=133+9*(1-setup)}
  {@const eggT=8*part(p,.51,.95)}
  {@const k=Math.min(7,Math.floor(eggT))}
  {@const f=eggT-k}
  {@const next=Math.min(7,k+1)}
  {@const retire=ease(p,.954,1)}
  {@const boardX=235+7*(1-setup)+7*retire}
  <g transform="translate(160 {plateY}) scale(1.48 1.89)" opacity={setup}>{@render plate()}</g>
  <!-- Keep the whisked dressing behind the leaves as the bowl empties. -->
  {#if away<1}<g transform="translate({x} {y}) rotate({37*tilt}) scale({s})">
    {@render dish(0,0)}<g transform="translate({46*tilt} 0) scale(1.27 1.04)">{@render vinaigrette(1-ease(p,.21,.40),1)}</g>
  </g>{/if}
  <g transform="translate({boardX} 47) scale(.51 .55) translate(-160 -117)" opacity={setup*(1-retire)}>{@render board()}</g>
  {#each order as group (group)}
    {#each batches[group] as v (v.i)}
      {@const at=.237+.073*(1-v.u)+.004*group}
      {@const slide=ease(p,at-.074,at)}
      {@const drop=part(p,at,at+.095)}
      {@const dx=s*mix(v.u*83,99,slide)}
      {@const dy=s*(17*v.v-6)*(1-slide)}
      <g transform="translate({mix(x+dx*Math.cos(a)-dy*Math.sin(a),cx+v.u*101,drop)} {mix(y+dx*Math.sin(a)+dy*Math.cos(a),plateY+v.v*30-3,drop*drop)}) rotate({v.angle+37*tilt*(1-drop)}) scale({mix(s,1.05,drop)})">{@render saladBit(v.kind,v.i)}</g>
    {/each}
  {/each}
  {#each dressingBits as b (b.i)}
    {@const at=.237+.073*(1-b.x)}
    {@const slide=ease(p,at-.074,at)}
    {@const drop=part(p,at,at+.1)}
    {@const dx=s*mix(84*b.x,99,slide)}
    {@const dy=s*(15*b.y-7)*(1-slide)}
    <g transform="translate({mix(x+dx*Math.cos(a)-dy*Math.sin(a),cx+101*b.x,drop)} {mix(y+dx*Math.sin(a)+dy*Math.cos(a),plateY+30*b.y-5,drop*drop)}) scale({mix(.82*s,.82,drop)}) rotate({b.angle})">{@render speck(b.i)}</g>
  {/each}
  {#each yolks as v,i (v)}
    {@const out=ease(eggT-i,.1,.65)}
    {@const sx=boardX+(i%4-1.5)*25}
    {@const sy=38+Math.floor(i/4)*21}
    {@const ex=cx+v[0]*119}
    {@const ey=plateY+v[1]*42-5}
    <g transform="translate({mix(sx,ex,out)} {mix(sy,ey,out)-15*Math.sin(Math.PI*out)}) rotate({mix(78,v[2],out)}) scale({mix(.48,.75,out)})" opacity={setup}>{@render eggFace()}</g>
  {/each}
  {#if p>.49 && p<.982}
    {@const out=ease(f,.1,.65)}
    {@const back=ease(f,.73,1)}
    {@const sx=boardX+(k%4-1.5)*25}
    {@const sy=38+Math.floor(k/4)*21}
    {@const tx=mix(sx,cx+yolks[k][0]*119,out)}
    {@const ty=mix(sy,plateY+yolks[k][1]*42-5,out)-15*Math.sin(Math.PI*out)}
    <g transform="translate({mix(tx,boardX+(next%4-1.5)*25,back)} {mix(ty,38+Math.floor(next/4)*21,back)-17*Math.sin(Math.PI*back)}) rotate(19) scale(.68)" opacity={ease(p,.49,.51)-ease(p,.95,.982)}>{@render tongs(.13+.72*(1-ease(f,0,.14)+ease(f,.65,.76)))}</g>
  {/if}
{/snippet}

{#if step===13}{@render dressing()}{:else if step===16}{@render assemble()}{:else if step===17}{@render serve()}{/if}
