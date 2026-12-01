<svelte:options namespace="svg" />

<script lang="ts">
  import { bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { plate, bread } from './BreadOmeletteFood.svelte';
  import { dish, scoop, topping, portions, garnishes } from './ChickenSaladWithMushroomsAndBaconFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const loads=[{x:-32,y:0},{x:36,y:-1},{x:7,y:6}];
  const batch=[0,2,1,0,2];
  const initial=[[-19,-2],[0,-3],[18,-1],[-13,3],[11,4]];
  const groupOf=(i:number)=>i<3?0:i<7?1:2;
  const owner=[0,4,2,3,4,3,2,0,3,1,4,2];
  const sample=[0,4];
</script>

{#if step===15}
  {@const t=3*part(p,.035,.49)}
  {@const k=Math.min(2,Math.floor(t))}
  {@const f=t-k}
  {@const clear=ease(p,.50,.61)}
  {@const src=72-160*clear}
  {@const dx=162}
  {@const dy=131}
  <g transform="translate({src} 67) scale(.71 .63)">{@render bowl()}</g>
  <g transform="translate({dx} {dy}) scale(1.17 1.15)">{@render dish()}</g>
  {#if p<.55}
    {@const next=Math.min(2,k+1)}
    {@const trip=ease(f,.23,.69)}
    {@const back=k<2?ease(f,.77,1):0}
    {@const depart=ease(p,.47,.55)}
    {@const x=mix(mix(src+loads[k].x*.41,dx+loads[k].x,trip),src+loads[next].x*.41,back)}
    {@const y=mix(mix(67+loads[k].y*.41,dy+loads[k].y,trip)-27*Math.sin(Math.PI*trip),67+loads[next].y*.41,back)-24*Math.sin(Math.PI*back)}
    <g transform="translate({x+29*depart} {y+4-23*(1-ease(f,.015,.19))*(1-back)-44*depart}) rotate({-14+22*trip}) scale(1.37)" opacity={1-depart}>{@render spoon()}</g>
  {/if}
  {#each portions as v,i (v)}
    {@const b=batch[i]}
    {@const gather=ease(t,b+.09,b+.23)}
    {@const carry=ease(t,b+.23,b+.69)}
    {@const release=ease(t,b+.68,b+.79)}
    {@const ox=mix(initial[i][0],loads[b].x*.41,gather)}
    {@const oy=mix(initial[i][1],loads[b].y*.41,gather)}
    {@const x=mix(src+ox,dx+mix(loads[b].x,v[0],release),carry)}
    {@const y=mix(65+oy,dy+mix(loads[b].y,v[1],release),carry)-27*Math.sin(Math.PI*carry)}
    <g transform="translate({x} {y}) rotate({v[2]}) scale({mix(.62,1.04,carry)})">{@render scoop()}</g>
  {/each}
  {#each [0,1,2] as group (group)}
    {@const clock=part(p,.51+.149*group,.667+.149*group)}
    {@const enter=ease(clock,0,.20)}
    {@const leave=ease(clock,.78,1)}
    {@const angle=-32*ease(clock,.16,.44)}
    {@const rad=angle*Math.PI/180}
    {@const lip=mix(345,205-group*16,enter)+149*leave}
    {@const ly=68-24*leave}
    {#if clock>0 && clock<1}
      <g transform="translate({lip} {ly}) rotate({angle}) scale(.61 .65) translate(78 0)">{@render plate()}</g>
    {/if}
    {#each garnishes as g,i (g)}
      {#if groupOf(i)===group && clock>0}
        {@const j=group===0?i:group===1?i-3:i-7}
        {@const at=.31+j*.054}
        {@const slide=1-ease(clock,at-.14,at)}
        {@const land=part(clock,at,at+.255)}
        {@const ox=(26+7*j)*slide}
        {@const oy=(j%2?4:-3)*slide}
        <g transform="translate({mix(lip+ox*Math.cos(rad)-oy*Math.sin(rad),dx+g[0],land)} {mix(ly+ox*Math.sin(rad)+oy*Math.cos(rad),dy+g[1]-5,land*land)}) rotate({mix(angle,g[2],land)}) scale({mix(.75,1,land)})">{@render topping(i)}</g>
      {/if}
    {/each}
  {/each}
{:else if step===16}
  {@const frame=ease(p,.02,.22)}
  {@const cx=mix(162,76,frame)}
  {@const cy=mix(131,64,frame)}
  {@const sc=mix(1,.71,frame)}
  {@const bx=mix(450,188,frame)}
  {@const by=143}
  {@const t=2*part(p,.23,.926)}
  {@const k=Math.min(1,Math.floor(t))}
  {@const f=t-k}
  {@const carry=(n:number)=>ease(t,n+.19,n+.68)}
  {@const gx=(n:number)=>bx+(n?24:-23)}
  {@const fx=(i:number,n:number,fly:number)=>mix(cx+portions[i][0]*sc,gx(n),fly)}
  {@const fy=(i:number,n:number,fly:number)=>mix(cy+portions[i][1]*sc,by-4+(n?2:-2),fly)-38*Math.sin(Math.PI*fly)}
  <g transform="translate({cx} {cy}) scale({1.17*sc} {1.15*sc})">{@render dish()}</g>
  <g transform="translate({bx} {by+4}) scale(1.36 1.63)">{@render plate()}</g>
  <g transform="translate({bx} {by}) rotate(-4) scale(2.14 1.72)">{@render bread()}</g>
  {#if p>.2 && p<.985}
    {@const fly=carry(k)}
    {@const back=k===0?ease(f,.73,1):0}
    {@const next=sample[1]}
    {@const leave=ease(p,.91,.985)}
    {@const x=mix(fx(sample[k],k,fly),cx+portions[next][0]*sc,back)}
    {@const y=mix(fy(sample[k],k,fly),cy+portions[next][1]*sc,back)-33*Math.sin(Math.PI*back)}
    <g transform="translate({x+31*leave} {y+4-28*(1-ease(f,0,.17))*(1-back)-54*leave}) rotate({7-25*fly*(1-back)}) scale(1.28)" opacity={ease(p,.20,.25)*(1-leave)}>{@render spoon()}</g>
  {/if}
  {#each portions as v,i (v)}
    {@const n=sample.indexOf(i)}
    {@const fly=n<0?0:carry(n)}
    <g transform="translate({fx(i,n,fly)} {fy(i,n,fly)}) rotate({v[2]}) scale({1.04*mix(sc,1.07,fly)})">{@render scoop()}</g>
  {/each}
  {#each garnishes as g,j (g)}
    {@const i=owner[j]}
    {@const v=portions[i]}
    {@const n=sample.indexOf(i)}
    {@const fly=n<0?0:carry(n)}
    {@const tx=mix(cx+g[0]*sc,gx(n)+(g[0]-v[0])*.65,fly)}
    {@const ty=mix(cy+(g[1]-5)*sc,by-8+(g[1]-v[1])*.74,fly)-38*Math.sin(Math.PI*fly)}
    <g transform="translate({tx} {ty}) rotate({g[2]}) scale({mix(sc,.95,fly)})">{@render topping(j)}</g>
  {/each}
{/if}
