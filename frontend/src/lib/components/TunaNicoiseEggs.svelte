<svelte:options namespace="svg" />

<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { bubbles } from './PierogiFood.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { egg } from './MushroomCroquetteFood.svelte';
  import { pourWater } from './MejadraKitchen.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { potato, eggFace, rounds, eggs } from './TunaNicoiseFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const inPan=[[-36,-2,-35],[-13,3,23],[11,-4,-27],[36,3,32]];
  const onPlate=[[38,119,-48],[57,113,-32],[76,121,43],[92,114,-28]];
  const scale=.94;
  const panels=[
    '-18,-27 3,-27 1,-14 -4,-9 -11,-11 -18,-6',
    '3,-27 18,-27 18,-5 12,-7 5,-5 -4,-9 1,-14',
    '-18,-6 -11,-11 -4,-9 -1,-2 -5,5 -11,4 -18,10',
    '-4,-9 5,-5 12,-7 18,-5 18,11 12,7 6,10 -5,5 -1,-2',
    '-18,10 -11,4 -5,5 6,10 1,17 4,25 -18,25',
    '6,10 12,7 18,11 18,25 4,25 1,17'
  ];
  const chips=[[-30,-2],[30,-2],[-38,-1],[38,-1],[-29,-8],[29,-8]];
</script>

{#snippet ovenInUse()}
  <g transform="translate(64 53) scale(.43) translate(-160 -92)"><KitchenOven heat={1} setting="200°C">
    <g transform="translate(160 119) scale(.71 .28) translate(-160 -111)">{@render tray()}
      {#each rounds as r (r.i)}<g transform="translate({r.x} {r.y}) rotate({r.a}) scale(.8)">{@render potato(r.i,.65,1,1)}</g>{/each}
    </g>
  </KitchenOven></g>
{/snippet}
{#snippet pan(x:number,y:number,s:number,heat:number)}
  <g transform="translate({x} {y}) scale({s}) translate(-160 -112)">{@render burner(160,172,heat)}<SoupVessel fill="#8f978c"/></g>
{/snippet}
{#snippet surface(x:number,y:number,s:number,level:number,heat:number)}
  <g transform="translate({x} {y}) scale({s}) translate(-160 -112)">
    {#if level>0}
      <ellipse cx="160" cy={114-2*level} rx={60*Math.sqrt(level)} ry={15*Math.sqrt(level)} fill="#92c0c9" stroke="none" opacity={.56*level}/>
      <path d="M111 115 q12 6 36 7 M178 103 q20 .8 28 4" fill="none" stroke="#d5e9e3" stroke-width="1.5" opacity={.87*level}/>
    {/if}
    {@render bubbles(p,heat)}
    {#if heat>0}<g opacity={heat}>{@render steam(163,91,p)}</g>{/if}
  </g>
{/snippet}
{#snippet shell(x:number,y:number,a:number,s:number)}<g transform="translate({x} {y}) rotate({a}) scale({s})">{@render egg(true)}</g>{/snippet}

{#snippet load()}
  {@const t=4*part(p,.035,.555)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@const nx=Math.min(k+1,3)}
  {@const carry=ease(f,.08,.56)}
  {@const back=ease(f,.64,1)}
  {@const level=ease(p,.58,.77)}
  {@const hot=ease(p,.74,.96)}
  {@render ovenInUse()}
  <g transform="translate(66 120) scale(.63 .95)">{@render plate()}</g>
  {@render pan(211,119,scale,hot)}
  {#if p<.56}
    {@const sx=mix(onPlate[k][0],211+inPan[k][0]*scale,carry)}
    {@const sy=mix(onPlate[k][1]+7,122+inPan[k][1]*scale,carry)-42*Math.sin(Math.PI*carry)}
    <g transform="translate({mix(sx,onPlate[nx][0],back)} {mix(sy,onPlate[nx][1]+7,back)-33*Math.sin(Math.PI*back)}) scale(.64)" opacity={1-ease(p,.53,.56)}>{@render slotted()}</g>
  {/if}
  <clipPath id="{id}-potfront"><path d="M0 0 H320 V119 H269 C264 140 156 140 153 119 H0Z"/></clipPath>
  {#each inPan as v,i (v)}
    {@const lift=ease(t-i,.08,.56)}
    {@const sx=mix(onPlate[i][0],211+v[0]*scale,lift)}
    {@const sy=mix(onPlate[i][1]-1,119+v[1]*scale,lift)-42*Math.sin(Math.PI*lift)}
    <g clip-path={lift>.97?'url(#'+id+'-potfront)':undefined}>{@render shell(sx,sy+.6*hot*Math.sin(33*p+i),mix(onPlate[i][2],v[2],lift),.52)}</g>
  {/each}
  {@render surface(211,119,scale,level,hot)}
  {#if p>.53 && p<.84}{@render pourWater(part(p,.53,.84),210,120)}{/if}
{/snippet}

{#snippet simmer()}
  {@const zoom=ease(p,.01,.30)}
  {@const x=211-50*zoom}
  {@const y=119-8*zoom}
  {@const s=scale+.24*zoom}
  {@const heat=1-.70*ease(p,.12,.43)}
  <g opacity={1-zoom}>{@render ovenInUse()}</g>
  {@render pan(x,y,s,heat)}
  {#each inPan as v,i (v)}{@render shell(x+v[0]*s,y+v[1]*s+heat*Math.sin(30*p+i*2),v[2],.55*s)}{/each}
  {@render surface(x,y,s,1,heat)}
  <g opacity={zoom} transform="translate(245 52) scale(1.13) translate(-245 -52)">{@render clock(245,52,'8–10′',part(p,.28,.96))}</g>
{/snippet}

{#snippet cool()}
  {@const setup=ease(p,0,.18)}
  {@const tx=mix(161,85,setup)}
  {@const ty=mix(111,109,setup)}
  {@const s=mix(1.18,.79,setup)}
  {@const bx=228+195*(1-setup)}
  {@const by=130}
  {@const t=4*part(p,.18,.84)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@const nx=Math.min(3,k+1)}
  {@const carry=ease(f,.10,.53)}
  {@const back=ease(f,.67,1)}
  {@const sx=mix(tx+s*inPan[k][0],bx+inPan[k][0],carry)}
  {@const sy=mix(ty+s*inPan[k][1]+4,by+inPan[k][1]-1,carry)-45*Math.sin(Math.PI*carry)}
  {@render pan(tx,ty,s,0)}
  <g transform="translate({bx} {by}) scale(1.01 .94)">{@render bowl()}<ellipse rx="63" ry="13.5" fill="#9ccfd5" stroke="none"/></g>
  {#each inPan as v,i (v)}
    {#if t<=i+.1}{@render shell(tx+v[0]*s,ty+v[1]*s,v[2],.55*s)}{/if}
  {/each}
  {@render surface(tx,ty,s,1,.29*(1-p))}
  {#if setup>.6 && p<.89}<g transform="translate({mix(sx,tx+s*inPan[nx][0],back)} {mix(sy,ty+s*inPan[nx][1]+4,back)-31*Math.sin(Math.PI*back)-28*ease(p,.84,.89)}) rotate({-21*ease(f,.55,.69)*(1-back)}) scale(.66)" opacity={setup*(1-ease(p,.83,.89))}>{@render slotted()}</g>{/if}
  {#each inPan as v,i (v)}
    {#if t>i+.1}
      {@const fly=ease(t-i,.1,.53)}
      {@const settle=ease(t-i,.53,.65)}
      {@render shell(mix(tx+v[0]*s,bx+v[0],fly),mix(ty+v[1]*s,by+v[1]-6,fly)-45*Math.sin(Math.PI*fly)+6*settle,v[2]+10*fly,mix(.55*s,.55,fly))}
      {#if settle>0 && settle<1}<ellipse cx={bx+v[0]} cy={by+v[1]+4} rx={9+9*settle} ry={2+2*settle} fill="none" stroke="#d8f4ec" stroke-width="1.5" opacity={1-settle}/>{/if}
    {/if}
  {/each}
  <ellipse cx={bx} cy={by} rx="63" ry="12.7" fill="#a8d7dc" opacity=".35" stroke="none"/>
  <path d="M{bx-56} {by+2} q12 5 24 5 m40 -14 q17 .6 22 3" fill="none" stroke="#e1f1ea" stroke-width="1.6"/>
{/snippet}

{#snippet peel()}
  {@render board()}
  {#each eggs as v,i (v)}
    {@const t=part(p,.025+i*.215,.29+i*.215)}
    {@const tap=ease(t,0,.08)-ease(t,.08,.15)}
    <g transform="translate({v[0]} {v[1]-7*tap}) rotate({8*tap}) scale(.78)">
      {#if t<.15}
        {@render egg(true)}
      {:else}
        {@render egg(false)}
        {#each panels as points,j (points)}
          {@const out=ease(t,.15+.10*j,.43+.10*j)}
          <clipPath id="{id}-shell{i}-{j}"><polygon {points}/></clipPath>
          <g transform="translate({chips[j][0]*out} {chips[j][1]*out-6*Math.sin(Math.PI*out)}) rotate({(j%2?34:-32)*out})"><g clip-path="url(#{id}-shell{i}-{j})">{@render egg(true)}</g></g>
        {/each}
        {#if t<.24}<path d="M-15 -7 l4 -4 7 2 3 7 -4 7 7 9" fill="none" stroke="#a27b5d" stroke-width="1.4"/>{/if}
      {/if}
    </g>
  {/each}
{/snippet}
{#snippet halve()}
  {@const t=4*part(p,.045,.94)}
  {@const k=Math.min(3,Math.floor(t))}
  {@const f=t-k}
  {@const travel=ease(f,.76,1)}
  {@const next=Math.min(3,k+1)}
  {@render board()}
  <defs>
    <clipPath id="{id}-left"><rect x="-20" y="-26" width="20" height="52"/></clipPath>
    <clipPath id="{id}-right"><rect x="0" y="-26" width="20" height="52"/></clipPath>
  </defs>
  {#each eggs as v,i (v)}
    {@const out=ease(t-i,.55,.86)}
    {#if out===0}
      <g transform="translate({v[0]} {v[1]}) scale(.78)">{@render egg(false)}</g>
    {:else}
      {#each [-1,1] as side (side)}
        <g transform="translate({v[0]+side*20*out} {v[1]}) rotate({side*14*out}) scale(.78)">
          {#if out<1}<g clip-path="url(#{id}-{side<0?'left':'right'})" opacity={1-out}>{@render egg(false)}</g>{/if}
          <g transform="scale({.37+.63*out} 1)" opacity={out}>{@render eggFace()}</g>
        </g>
      {/each}
    {/if}
  {/each}
  {#if p<1}
    {@const down=part(f,.08,.55)-ease(f,.59,.78)}
    <g opacity={1-ease(p,.94,1)}><ChefKnife transform="translate({mix(eggs[k][0],eggs[next][0],travel)} {mix(eggs[k][1],eggs[next][1],travel)-26+44*down}) rotate(-106) scale(.49) translate(48 22)"/></g>
  {/if}
{/snippet}

{#if step===6}{@render load()}{:else if step===7}{@render simmer()}{:else if step===8}{@render cool()}{:else if step===9}{@render peel()}{:else if step===10}{@render halve()}{/if}
