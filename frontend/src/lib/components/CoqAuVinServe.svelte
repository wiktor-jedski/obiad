<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { casserole } from './BeefBourguignonFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { platter, pool, piece, bites, chicken, joints, caps, herbs, mushroom, bouquet } from './CoqAuVinFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const potX=103,potY=80,plateX=218,plateY=143;
  const garnishes=bites.map((b,n)=>{const a=n*Math.PI*2/bites.length;return [92*Math.cos(a),23*Math.sin(a)-1]});
  const dx=157,dy=139;
</script>

{#snippet pan(x:number,y:number,k:number,level:number,thick:number)}
  <g transform="translate({x} {y}) scale({k})"><g transform="translate(-160 -93)">{@render casserole(-1,'#776149')}</g>{@render pool(level,thick)}</g>
{/snippet}
{#snippet transfer()}
  {@const t=8*part(p,.035,.51)}
  {@const scoops=3*part(p,.515,.835)}
  {@const discard=ease(p,.858,.96)}
  {@render pan(potX,potY,.69,1,.57)}
  <g transform="translate({plateX} {plateY}) scale(.79)">{@render platter()}{@render steam(p,.21*(1-ease(p,.2,.6)))}</g>
  <g transform="translate(248 51)">
    <path d="M-22 -8l7 -14q1 -3 5 -3h20q4 0 6 3l8 14Z" fill="#929d94" stroke="#525d56"/>
    <ellipse rx="23" ry="7" fill="#4a554f" stroke="#9fa99e" stroke-width="2.5"/>
    <path d="M-14 1q8 -5 12 -3m3 3 10 -3" fill="none" stroke="#b48b60" stroke-width="2.5"/>
  </g>
  {#each joints as a,i (a)}
    {@const f=t-i}
    {@const move=ease(f,.11,.84)}
    {@const x=mix(potX+.68*a[0],plateX+.79*a[0],move)}
    {@const y=mix(potY+.67*a[1],plateY+.91*a[1],move)-38*Math.sin(Math.PI*move)}
    <g transform="translate({x} {y}) rotate({a[2]}) scale({.48+.17*move})">{@render chicken(id,i,1,.69,1)}</g>
    {#if f>0 && f<1}<g transform="translate({x} {y-2-9*(1-ease(f,0,.11))-6*ease(f,.85,1)}) scale(.62)" opacity={ease(f,0,.05)-ease(f,.94,1)}>{@render tongs(1-ease(f,.04,.12)+ease(f,.86,.96))}</g>{/if}
  {/each}
  {#each [0,1,2] as group (group)}
    {@const f=scoops-group}
    {@const scoop=ease(f,.05,.22)}
    {@const travel=ease(f,.24,.71)}
    {@const unload=ease(f,.71,.94)}
    {@const sx=mix(potX+(group-1)*21,plateX+(group-1)*28,travel)}
    {@const sy=mix(potY,plateY-4,travel)-30*Math.sin(Math.PI*travel)}
    {#if f>0 && f<1}<g transform="translate({sx} {sy+2}) rotate({13*unload}) scale(.83)" opacity={ease(f,0,.07)-ease(f,.94,1)}>{@render slotted()}</g>{/if}
    {#each bites.slice(10*group,10*group+10) as b,j (b)}
      {@const n=10*group+j}
      {@const gx=garnishes[n][0]}
      {@const gy=garnishes[n][1]}
      <g transform="translate({mix(mix(potX+.68*b.pt[0],sx+(j%4-1.5)*5,scoop),plateX+.79*gx,unload)} {mix(mix(potY+.67*b.pt[1],sy+(Math.floor(j/4)-1)*3,scoop),plateY+.79*gy,unload)}) rotate({n*19}) scale({b.kind==='bacon'?.47:.54})">{@render piece(b.kind,b.i,1)}</g>
    {/each}
  {/each}
  {@const hx=mix(potX+3,248,discard)}
  {@const hy=mix(potY,51,discard)-32*Math.sin(Math.PI*discard)+14*ease(p,.946,.975)}
  <g transform="translate({hx} {hy}) scale(.47)">{@render bouquet(1,1,.8)}</g>
  <g transform="translate(248 51)">
    <path d="M-23 0Q0 12 23 0l-4 26q-18 9-38 0Z" fill="#8a9991" stroke="#535f58"/>
    <path d="M-12 9l2 15m10-14v16m12-17-2 15" fill="none" stroke="#b5c1b6" stroke-width="2"/>
  </g>
  {#if p>.83 && p<.99}<g transform="translate({hx} {hy-13*(1-ease(p,.83,.86))-25*ease(p,.946,.985)}) rotate(14) scale(.67)" opacity={ease(p,.83,.85)-ease(p,.97,.99)}>{@render tongs(1-ease(p,.84,.86)+ease(p,.946,.96))}</g>{/if}
{/snippet}
{#snippet plated()}
  {@const fungi=step===22}
  {@const pouring=step===23}
  {@const parsley=step===24}
  {@const t=fungi || parsley?part(p,.03,.96):1}
  {@const time=pouring?2*part(p,.02,.96):parsley?2:0}
  {@const n=Math.min(1,Math.floor(time))}
  {@const f=time-n}
  {@const pick=ease(f,.04,.15)}
  {@const move=ease(f,.17,.44)}
  {@const flow=part(f,.49,.82)}
  {@const back=ease(f,.85,1)}
  {@const end=dx-74+74*n+74*flow}
  {@const sauce=(n+flow)/2}
  {@const wet=(x:number)=>ease(dx-79+161*sauce,dx+x-7,dx+x+7)}
  {@const lx=mix(mix(72,end,move),71,back)}
  {@const ly=mix(mix(64-13*(1-pick),98,move)-36*Math.sin(Math.PI*move),54,back)-14*Math.sin(Math.PI*back)}
  <g transform="translate({dx} {dy})">{@render platter()}
    {#if sauce>0}<clipPath id="{id}-sauce"><ellipse rx="96" ry="25"/></clipPath><g clip-path="url(#{id}-sauce)"><ellipse cx={-78+75*sauce} cy="1" rx={93*sauce} ry={23*Math.min(1,sauce*3)} fill="#753f37" stroke="#9f6552" stroke-width="1.6"/><path d="M-74 6q9 8 26 9m26 6q13 2 24 .6" fill="none" stroke="#c8896c" opacity={sauce*.86}/></g>{/if}
    {#each bites as b,i (b)}<g transform="translate({garnishes[i][0]} {garnishes[i][1]}) rotate({i*19}) scale({b.kind==='bacon'?.60:.68})">{@render piece(b.kind,b.i,1)}</g>{/each}
    {#each joints as a,i (a)}
      <g transform="translate({a[0]} {a[1]*1.17}) rotate({a[2]}) scale(.83)">{@render chicken(id,i,1,.69,1)}
        {#if sauce>0}<g opacity={wet(a[0])}><path d="M-16 -2q8 -6 15 -4q10 3 16 1l2 3q-10 5 -19 1q-7 -2 -12 2Z" fill="#774135" stroke="#8c5141" stroke-width=".8"/><path d="M-10 -2q6 -3 11 -.7" stroke="#ca8b69" fill="none" stroke-width="1.6"/></g>{/if}
      </g>
    {/each}
  </g>
  {#if fungi && t<1}<g transform={tipPose(t,165,74,45,86)}>{@render plate()}</g>{/if}
  {#each caps as a,i (a)}
    <g transform={fungi?feedPose(t,165,74,45,a[0]/75,a[1]/17,i/8,dx+a[0],dy+a[1]*1.17-2):`translate(${dx+a[0]} ${dy+a[1]*1.17-2})`}>
      <g transform="rotate({i*27%44-19}) scale(.76)">{@render mushroom(!!a[2],1)}{#if sauce>0}<path d="M-7 -4q3 -5 10 -4l4 4q-5 -2 -9 1q-4 2 -5 -1Z" fill="#784233" stroke="none" opacity={wet(a[0])}/>{/if}</g>
    </g>
  {/each}
  {#if pouring}
    {@render pan(68,62,.44,Math.max(.05,.94-.73*(n+pick)/2),1)}
    {@const tilt=ease(f,.43,.50)-ease(f,.82,.87)}
    {@const stream=ease(f,.48,.515)-ease(f,.80,.84)}
    {#if stream>0}<path d="M{lx+3} {ly+3}Q{end+4} {ly+17} {end} {dy-4+4*Math.sin(flow*Math.PI*2)}" fill="none" stroke="#854a3d" stroke-width={5.6*stream}/>{/if}
    <g transform="translate({lx} {ly}) rotate({35*tilt}) scale(.78) translate(6 0)" opacity={1-ease(p,.96,1)}><KitchenLadle full={pick*(1-flow)} liquid="#793f35"/></g>
  {:else if parsley}
    {#if t<1}<g transform={tipPose(t,132,73,34,86)}>{@render plate()}</g>{/if}
    {#each herbs as a,i (a)}<g transform={feedPose(t,132,73,34,a[0]/80,a[1]/20,i/(herbs.length-1),dx+a[0],dy+a[1]-4)}><g transform="rotate({a[2]}) scale(.59)">{@render chopped()}</g></g>{/each}
  {/if}
{/snippet}
{#if step===18}{@render transfer()}{:else}{@render plated()}{/if}
