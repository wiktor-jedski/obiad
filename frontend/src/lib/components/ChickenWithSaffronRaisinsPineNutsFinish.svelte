<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { riceMound } from './LambBiryaniFood.svelte';
  import { raisin } from './LambPilafPlovFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { crystals, mill } from './IrishStewFood.svelte';
  import { ease, part, mix, spoon } from './ZucchiniKitchen.svelte';
  import { hob, base, bits, stock, pine, joint, cuts, seasoning } from './ChickenWithSaffronRaisinsPineNutsFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const pi=Math.PI;
  // Two spoonfuls, swept in opposite directions, make one layer on the sheet.
  const nuts=Array.from({length:28},(_,i)=>{const batch=Math.floor(i/14),j=i%14,col=Math.floor(j/2),row=j%2;return {i,batch,at:.11+j*.044,x:80+(batch?6-col:col)*25+7*row,y:90+batch*25+row*12,angle:i*47%144-69};});
  const garnishes=cuts.flatMap(([x,y,a],i)=>Array.from({length:6},(_,j)=>({i,j,herb:j>=3,dx:[-9,1,7,-8,-1,6][j],dy:[2,-3,3,-4,4,-2][j],angle:a+(j*63+i*19)%120-60}))).sort((a,b)=>cuts[a.i][0]+a.dx-cuts[b.i][0]-b.dx);
  function nutPass(batch:number){return part(p,.01+.166*batch,.176+.166*batch);}
  function spoonX(t:number,batch:number){return mix(batch?241:77,batch?75:242,ease(t,.04,.79));}
  const layout=$derived(ease(p,.43,.57));
  const panK=$derived(1-.39*layout);
  const panX=$derived(146-66*layout);
  const panY=$derived(120-53*layout);
  function serving(i:number){
    const n=i===0?0:i===4?1:-1;
    const phase=n<0?-1:2*part(p,.56,.81)-n;
    const carry=ease(phase,.15,.82);
    const x=mix(panX+(cuts[i][0]-146)*panK,n===0?172:195,carry);
    const y=mix(panY+(cuts[i][1]-120)*panK,n===0?137:154,carry)-24*Math.sin(pi*carry);
    return {x,y,k:mix(.83*panK,.93,carry),angle:cuts[i][2]+(n===0?-8:8)*carry,grip:ease(phase,0,.14)-ease(phase,.83,.97)};
  }
  const seasonedSites=$derived(seasoning.map((site,i)=>{
    if(i>=cuts.length) return site;
    const s=serving(i);
    return [146+(s.x-panX)/panK,120+(s.y-panY)/panK];
  }));
  function garnishTime(herb:boolean){return herb?part(p,.205,.425):part(p,.014,.219);}
  const sauce='#ac7033';
</script>

{#snippet nutTray(gold:number)}
  {@render tray()}
  {#each nuts as n (n.i)}
    {@const t=nutPass(n.batch)}
    {@const f=part(t,n.at,n.at+.17)}
    {#if f>0}
      <g transform="translate({mix(spoonX(n.at,n.batch)-5,n.x,f)} {mix(53,n.y,f*f)}) rotate({n.angle+29*(1-f)}) scale(.87)">{@render pine(n.i,gold)}</g>
    {/if}
  {/each}
{/snippet}
{#snippet feedNuts(batch:number)}
  {@const t=nutPass(batch)}
  {@const exit=ease(t,.82,1)}
  {#if t<1}<g transform="translate({spoonX(t,batch)} {54-25*exit}) rotate({-24*ease(t,.02,.22)})" opacity={1-exit}>
    {@render spoon()}
    {#each nuts as n (n.i)}{#if n.batch===batch && t<=n.at}<g transform="translate({((n.i%14)%5-2)*3.5} {Math.floor((n.i%14)/5)*2.6-5}) rotate({n.angle}) scale(.50)">{@render pine(n.i,0)}</g>{/if}{/each}
  </g>{/if}
{/snippet}
{#snippet garnish(herb:boolean,i:number)}
  {#if herb}<g transform="scale(.73)">{@render chopped()}</g>{:else}<g transform="scale(.64)">{@render pine(i,1)}</g>{/if}
{/snippet}
{#snippet sprinkle(herb:boolean)}
  {@const t=garnishTime(herb)}
  {@const leave=ease(t,.82,1)}
  {@const cx=mix(80,215,ease(t,.045,.78))}
  <g transform="translate({cx+24*leave} {59-30*leave}) rotate({-26*ease(t,.02,.19)})" opacity={1-leave}>
    {@render spoon()}
    {#each garnishes as g,j (g)}
      {#if g.herb===herb && t<.10+.56*j/(garnishes.length-1)}<g transform="translate({(j%5-2)*3.5} {Math.floor(j%12/4)*2.5-5}) rotate({g.angle}) scale(.79)">{@render garnish(herb,j)}</g>{/if}
    {/each}
  </g>
{/snippet}

{#if step===11}
  {@const approach=ease(p,.35,.47)}
  {@const load=ease(p,.47,.55)}
  {@const close=ease(p,.55,.63)}
  {@const gold=ease(p,.63,.79)}
  {@const open=ease(p,.78,.85)}
  {@const pull=ease(p,.85,.92)}
  {@const leave=ease(p,.90,.98)}
  {@const inside=load-pull}
  {@const ovenX=330*(1-approach+leave)}
  {@const cy=112+39*(approach-leave)-38*inside}
  {@const sx=1-.19*(approach-leave)-.13*inside}
  {@const sy=1-.27*(approach-leave)-.34*inside}
  {#if approach>0 && leave<1}<g transform="translate({ovenX} 0)"><KitchenOven setting="200°C" timing="10 min" heat={1} door={1-close+open}>
    {#if p>=.47 && p<.92}<g transform="translate({160-ovenX} {cy}) scale({sx} {sy}) translate(-160 -112)">{@render nutTray(gold)}</g>{/if}
  </KitchenOven></g>{/if}
  {#if p<.47 || p>=.92}<g transform="translate(160 {cy}) scale({sx} {sy}) translate(-160 -112)">{@render nutTray(gold)}</g>{/if}
  {#if p<.176}{@render feedNuts(0)}{:else if p<.343}<g opacity={ease(p,.176,.185)}>{@render feedNuts(1)}</g>{/if}
{:else if step===15}
  {@const scoop=ease(p,.78,.83)}
  {@const carry=ease(p,.831,.903)}
  {@const tip=ease(p,.905,.935)}
  {@const empty=ease(p,.932,.966)}
  {@const away=ease(p,.965,.997)}
  {@const lx=mix(panX+4,183,carry)+36*away}
  {@const ly=mix(panY-9*(1-scoop),125,carry)-31*Math.sin(pi*carry)-36*away}
  <g transform="translate({panX} {panY}) scale({panK}) translate(-146 -120)">{@render hob(.26*(1-layout),.36,.78)}{@render stock(1,1)}{@render base()}{@render bits('thyme',1)}{@render bits('raisin',1)}</g>
  {#if layout>0}<g transform="translate({210+205*(1-layout)} 145)">
    <g transform="scale(1.19 1.55)">{@render plate()}</g>
    <g transform="translate(36 -5)">{@render riceMound(28,16,1)}</g>
    {#if empty>0}<g transform="translate(-27 2) scale({Math.sqrt(empty)})"><path d="M-36 3Q-34 -8 -18 -9Q0 -15 12 -9Q28 -12 30 -1Q37 6 20 9Q-3 15 -16 11Q-36 12 -36 3Z" fill={sauce} stroke="#99612c" stroke-width="1.1"/><path d="M-25 6q6 3 12 2m25 0 7 -2" fill="none" stroke="#ebba70" stroke-width="1.4"/>
      {#each [[-25,5],[9,-7],[17,5],[-5,9]] as site,i (site)}<g transform="translate({site[0]} {site[1]}) rotate({i*38}) scale(.57)">{@render raisin()}</g>{/each}
    </g>{/if}
  </g>{/if}
  {#each cuts as c,i (c)}
    {@const s=serving(i)}
    <g transform="translate({s.x} {s.y}) rotate({s.angle}) scale({s.k})">{@render joint(id,i,1,i<4?1:.82,1)}</g>
  {/each}
  <g transform="translate({panX} {panY}) scale({panK}) translate(-146 -120)">
    {@render crystals(1,106,58,120,56,false,seasonedSites)}{@render mill(1,202,68,120,55,seasonedSites)}
  </g>
  {#each garnishes as g,j (g)}
    {@const t=garnishTime(g.herb)}
    {@const at=.1+.56*j/(garnishes.length-1)}
    {@const f=part(t,at,at+.18)}
    {@const s=serving(g.i)}
    {@const a=s.angle*pi/180}
    {#if t>=at}<g transform="translate({mix(mix(80,215,ease(at,.045,.78))-5,s.x+s.k*(g.dx*Math.cos(a)-g.dy*Math.sin(a)),f)} {mix(58,s.y+s.k*(g.dx*Math.sin(a)+g.dy*Math.cos(a)),f*f)}) rotate({g.angle}) scale({mix(.78,s.k,f)})">{@render garnish(g.herb,j)}</g>{/if}
  {/each}
  {#if p<.219}{@render sprinkle(false)}{/if}
  {#if p>=.205 && p<.425}<g opacity={ease(p,.205,.22)}>{@render sprinkle(true)}</g>{/if}
  {#each [0,4] as i (i)}
    {@const s=serving(i)}
    {#if s.grip>0}<g transform="translate({s.x-3} {s.y-2-9*(1-s.grip)}) rotate(-18) scale(.63)" opacity={Math.min(1,3*s.grip)}>{@render tongs(1-s.grip)}</g>{/if}
  {/each}
  {#if p>.78 && away<1}
    {@const rad=-48*tip*pi/180}
    {@const spoutX=lx-10*.81*Math.cos(rad)}
    {@const spoutY=ly-10*.81*Math.sin(rad)}
    {@const head=part(p,.923,.936)}
    {@const tail=part(p,.958,.97)}
    {#if head>tail}<path d="M{mix(spoutX,183,tail)} {mix(spoutY,147,tail)} L{mix(spoutX,183,head)} {mix(spoutY,147,head)}" stroke={sauce} stroke-width="3.7" fill="none"/>{/if}
    <g transform="translate({lx} {ly}) rotate({-48*tip}) scale(.81) translate(11 1)" opacity={scoop*(1-away)}><KitchenLadle full={scoop*(1-empty)} liquid={sauce}/></g>
  {/if}
{/if}
