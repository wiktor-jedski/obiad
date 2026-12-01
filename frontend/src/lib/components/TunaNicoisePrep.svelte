<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, sieve, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { onionHalf } from './MejadraOnion.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { crescent, fillet, tunaTin, tuna } from './TunaNicoiseFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const rows=[99,144];
  const bands=[-17,-5,4,17];
  const cross=[-45,-34,-23,-12,-1,10,21,32,45];
  const onionEdges=[-2,6,13,20,27,34,41,48,55,62,69,76];
  const flakes=sites(17);
</script>

{#snippet blade(x:number,y:number,angle:number,s:number)}<ChefKnife transform="translate({x} {y}) rotate({angle}) scale({s}) translate(48 22)"/>{/snippet}

{#snippet mince()}
  {@const slit=4*part(p,.035,.40)}
  {@const cut=7*part(p,.44,.95)}
  {@const k=Math.min(6,Math.floor(cut))}
  {@const f=cut-k}
  {@render board()}
  <defs>
    <g id="{id}-tomato">{@render fillet()}</g>
    {#each bands.slice(1) as hi,r (hi)}
      {#each cross.slice(1) as right,c (right)}
        <clipPath id="{id}-bit{r}-{c}"><rect x={cross[c]} y={bands[r]} width={right-cross[c]} height={hi-bands[r]}/></clipPath>
      {/each}
    {/each}
  </defs>
  {#each rows as y,h (y)}
    {@const strips=slit-2*h}
    {#if strips<.59}
      <use href="#{id}-tomato" transform="translate(169 {y})"/>
    {:else}
      {#each bands.slice(1) as hi,r (hi)}
        {@const waiting=strips<1.59}
        {@const bottom=waiting && r===1?bands[3]:hi}
        {@const middle=(bottom+bands[r])/2}
        {@const spread=r===0?-3.8*ease(strips,.59,.85):r===2?3.8*ease(strips,1.59,1.85):0}
        {@const hit=.08+.56*(y+bottom+spread-77)/89}
        {@const done=Math.min(7,Math.max(0,Math.floor(cut-hit)+1))}
        {#if !waiting || r<2}
          {#if done<7}
            <g transform="translate(169 {y+spread})">
              <clipPath id="{id}-rest{h}-{r}"><rect x={cross[done]} y={bands[r]} width={45-cross[done]} height={bottom-bands[r]}/></clipPath>
              <use href="#{id}-tomato" clip-path="url(#{id}-rest{h}-{r})"/>
            </g>
          {/if}
          {#each cross.slice(1) as right,c (right)}
            {#if c<done || done===7}
              {@const mid=(right+cross[c])/2}
              {@const released=ease(cut,Math.min(c,6)+hit,Math.min(c,6)+hit+.23)}
              {@const dx=(c===7?8:-(7-c)*4.5)+((3*r+2*c+h)%5-2)*2}
              {@const dy=(r-1)*1.5+((3*c+5*r+h)%7-3)*1.2}
              <g transform="translate({169+dx*released} {y+spread+dy*released}) rotate({((7*c+3*r+h)%9-4)*5*released} {mid} {middle})">
                <use href="#{id}-tomato" clip-path="url(#{id}-bit{r}-{c})"/>
              </g>
            {/if}
          {/each}
        {/if}
      {/each}
    {/if}
  {/each}
  {#if p<.44}
    {@const n=Math.min(3,Math.floor(slit))}
    {@const u=slit-n}
    {@const v=Math.min(3,n+1)}
    {@const travel=ease(u,.67,1)}
    {@const y=rows[Math.floor(n/2)]+bands[1+n%2]}
    {@const yy=rows[Math.floor(v/2)]+bands[1+v%2]}
    <g opacity={1-ease(p,.40,.44)}>{@render blade(124+90*(part(u,.08,.59)-travel),mix(y,yy,travel)-12*Math.sin(Math.PI*travel),166,.52)}</g>
  {:else if p<1}
    {@const down=part(f,.08,.64)-ease(f,.67,.85)}
    <g opacity={ease(p,.42,.45)-ease(p,.95,1)}>{@render blade(169+mix(cross[k+1],cross[Math.min(7,k+2)],ease(f,.85,1)),77+89*down,-106,.53)}</g>
  {/if}
{/snippet}

{#snippet sliceOnion()}
  {@const count=onionEdges.length-2}
  {@const t=count*part(p,.035,.94)}
  {@const k=Math.min(count-1,Math.floor(t))}
  {@const f=t-k}
  {@const left=148}
  {@const s=1.30}
  {@render board()}
  <defs><g id="{id}-onion" class="red-onion">{@render onionHalf()}</g></defs>
  {@const done=Math.min(count,Math.max(0,Math.floor(t-.57)+1))}
  {#if done<count}
    <g transform="translate({left} 138) scale({s} 1.03)">
      <clipPath id="{id}-rest"><rect x={onionEdges[done]} y="-53" width={76-onionEdges[done]} height="63"/></clipPath>
      <use href="#{id}-onion" clip-path="url(#{id}-rest)"/>
    </g>
  {/if}
  {#each onionEdges.slice(1) as right,i (right)}
    {@const out=ease(t-Math.min(i,count-1),.57,.96)}
    {@const center=(onionEdges[i]+right)/2}
    {@const body=Math.sqrt(Math.max(.12,1-((center-37)/40)**2))}
    {@const x=mix(left+s*center,54+i*20,out)}
    {@const y=mix(138,124+((i%2)-.5)*12,out)}
    {#if out>0}
      <g transform="translate({x} {y})">
        {#if out<1}<clipPath id="{id}-layer{i}"><rect x={onionEdges[i]} y="-53" width={right-onionEdges[i]} height="63"/></clipPath>
          <g transform="scale({s} 1.03) translate({-center} 0)" opacity={1-out}><use href="#{id}-onion" clip-path="url(#{id}-layer{i})"/></g>
        {/if}
        <g transform="rotate({-68+6*(i%3)}) scale({body*1.35} {body})" opacity={out}>
          {@render crescent()}<g transform="scale(.67)">{@render crescent()}</g>
        </g>
      </g>
    {/if}
  {/each}
  {#if p<1}
    {@const down=part(f,.07,.57)-ease(f,.60,.82)}
    <g opacity={1-ease(p,.94,1)}>{@render blade(left+s*mix(onionEdges[k+1],onionEdges[Math.min(count,k+2)],ease(f,.82,1)),73+66*down,-106,.50)}</g>
  {/if}
{/snippet}

{#snippet drain()}
  {@const tip=ease(p,.035,.27)-ease(p,.74,.88)}
  {@const away=ease(p,.76,.98)}
  {@const lipX=139-156*away}
  {@const lipY=64-36*away}
  {@const angle=tip*104*Math.PI/180}
  {@const stream=ease(p,.20,.27)-ease(p,.65,.76)}
  {@const level=1-ease(p,.23,.69)}
  {@render basin()}
  {#each [-27,-15,0,14,25] as dx,i (dx)}
    {@const drop=(p*6+i*.21)%1}
    <ellipse cx={181+dx} cy={152+drop*18} rx="1.6" ry="3" opacity={Math.sin(Math.PI*drop)*(ease(p,.27,.39)-ease(p,.77,.95))} fill="#bed2c8" stroke="none"/>
  {/each}
  <g transform="translate(181 117)">{@render sieve()}</g>
  {#if stream>0}<path d="M{lipX} {lipY} Q155 69 162 {mix(68,117,stream)}" fill="none" stroke="#d7c6a5" stroke-width={5.5*stream}/>{/if}
  {#if away<1}<g transform="translate({lipX} {lipY}) rotate({104*tip}) scale(1.40 1.03) translate(-19 0)">{@render tunaTin(level)}</g>{/if}
  {#each flakes as v (v.i)}
    {@const at=.27+v.i*.019}
    {@const slide=1-ease(p,at-.14,at)}
    {@const drop=part(p,at,at+.15)}
    {@const dx=(-25+18*v.x)*slide}
    {@const dy=2.3*v.y*slide}
    {@const x=mix(lipX+dx*Math.cos(angle)-dy*Math.sin(angle),181+45*v.x,drop)}
    {@const y=mix(lipY+dx*Math.sin(angle)+dy*Math.cos(angle),115+6.6*v.y-6*(1-v.x*v.x),drop*drop)}
    <g transform="translate({x} {y}) rotate({v.angle+104*tip*(1-drop)}) scale({mix(.49,.86,drop)} {mix(.28,.91,drop)})">{@render tuna(v.i)}</g>
  {/each}
{/snippet}

{#if step===12}{@render mince()}{:else if step===14}{@render sliceOnion()}{:else if step===15}{@render drain()}{/if}

<style>
  .red-onion :global(path:nth-child(1)) {fill:#ae7795;stroke:#774763;}
  .red-onion :global(path:nth-child(2)) {fill:#f1d9e3;stroke:#a4688b;}
  .red-onion :global(path:nth-child(3)) {stroke:#b47c9d;}
</style>
