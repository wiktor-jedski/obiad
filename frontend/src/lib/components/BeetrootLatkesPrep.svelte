<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { mint } from './PotatoSaladFood.svelte';
  import { beet, bulb, shred, strands } from './BeetrootLatkesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const roots=[[94,111],[218,133]];
  const queue=[[68,103],[61,147]];
  const lanes=[-28,-9,10];
  const sides=[-1,1];
  const mintLeaves=[[146,120,-16],[163,119,10],[174,127,-9],[150,130,13],[166,131,-13]];
  const rowEdges=[99,115,121,127,133,148];
  const colEdges=[120,135,142,149,156,163,170,177,184,199];
  const tops=rowEdges.slice(0,-1), lefts=colEdges.slice(0,-1);
</script>

{#snippet peel()}
  {@const t=2*part(p,.035,.94)}
  {@render board()}
  {#each roots as [x,y],i (x)}
    {@const laps=3*part(t-i,.07,.87)}
    <g transform="translate({x} {y})">
      {@render beet()}
      {#each lanes as top,j (top)}
        {@const sweep=ease(laps-j,.08,.70)}
        {@const release=ease(laps-j,.71,.98)}
        {@const edge=mix(-33,50,sweep)}
        <clipPath id="{id}-skin{i}-{j}"><rect x={edge} y={top} width={51-edge} height="19"/></clipPath>
        {#if sweep<1}<g clip-path="url(#{id}-skin{i}-{j})">{@render bulb(true)}</g>{/if}
        {#if sweep>0}
          {@const finish=j===1?45:24}
          {@const trace=mix(-26,finish,sweep)}
          <g transform="translate({mix(trace,-12+10*j,release)} {mix(top+10,31+3*(j%2),release)}) rotate({-17+10*j+13*release}) scale({sweep} 1)">
            <path d="M0 0q-7 6 -14 2t-13 3q-2 2 3 3" fill="none" stroke="#86595e" stroke-width="4"/>
            <path d="M-1 0q-7 5 -13 1t-11 2" fill="none" stroke="#c88789" stroke-width="1.25"/>
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if p<.975}
    {@const current=Math.min(1,Math.floor(t))}
    {@const f=t-current}
    {@const laps=3*part(f,.07,.87)}
    {@const j=Math.min(2,Math.floor(laps))}
    {@const phase=laps-j}
    {@const sweep=ease(phase,.08,.70)}
    {@const retreat=ease(phase,.71,1)}
    {@const next=roots[Math.min(1,current+1)]}
    {@const move=ease(f,.87,1)}
    {@const sx=roots[current][0]+mix(mix(-26,j===1?47:26,sweep),-26,retreat)}
    {@const sy=roots[current][1]+mix(lanes[j]+10,j===2?-18:lanes[j]+29,retreat)-8*Math.sin(retreat*Math.PI)}
    <g transform="translate({mix(sx,next[0]-26,move)} {mix(sy,next[1]-18,move)-17*Math.sin(Math.PI*move)-16*(1-ease(t,0,.07))}) rotate(68) scale(1.13)" opacity={1-ease(p,.94,.975)}>{@render peeler()}</g>
  {/if}
{/snippet}

{#snippet trim()}
  {@const t=4*part(p,.035,.94)}
  {@render board()}
  <defs>
    <g id="{id}-whole">{@render beet()}</g>
    <clipPath id="{id}-crown"><rect x="-54" y="-32" width="32" height="64"/></clipPath>
    <clipPath id="{id}-body"><rect x="-22" y="-32" width="47" height="64"/></clipPath>
    <clipPath id="{id}-tail"><rect x="25" y="-32" width="29" height="64"/></clipPath>
  </defs>
  {#each roots as [x,y],i (x)}
    <g transform="translate({x} {y})">
      <use href="#{id}-whole" clip-path="url(#{id}-body)"/>
      {#each sides as side,j (side)}
        {@const detach=ease(t-(2*i+j),.57,.82)}
        {@const cut=side<0?-22:25}
        <g transform="translate({side*14*detach} {side*3*detach}) rotate({side*12*detach} {cut} 0)"><use href="#{id}-whole" clip-path="url(#{id}-{side<0?'crown':'tail'})"/></g>
        {#if detach>0}
          <ellipse cx={cut} cy={side<0?.3:2} rx={2.2*detach} ry={side<0?16.8:9.2} fill="#d95073" stroke="#92233f" stroke-width=".95"/>
          <path d="M{cut} {side<0?-10:-4}q{-1.4*side} 6 0 {side<0?21:12}" fill="none" stroke="#f18c9a" stroke-width=".9"/>
        {/if}
      {/each}
    </g>
  {/each}
  {#if p<.98}
    {@const k=Math.min(3,Math.floor(t))}
    {@const f=t-k}
    {@const next=Math.min(3,k+1)}
    {@const travel=ease(f,.8,1)}
    {@const down=ease(f,.09,.57)-ease(f,.63,.8)}
    {@const x=mix(roots[k>>1][0]+(k%2?25:-22),roots[next>>1][0]+(next%2?25:-22),travel)}
    {@const y=mix(roots[k>>1][1],roots[next>>1][1],travel)-34+(k%2?48:54)*down}
    <g opacity={1-ease(p,.94,.98)}><ChefKnife transform="translate({x} {y}) rotate(-104) scale(.66) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet grate()}
  {@const t=2*part(p,.018,.92)}
  {@const exit=ease(p,.91,.985)}
  <defs><clipPath id="{id}-trimmed"><rect x="-22" y="-31" width="47" height="62"/></clipPath>
    <g id="{id}-root"><g clip-path="url(#{id}-trimmed)">{@render bulb()}</g><ellipse cx="25" cy="2" rx="1.9" ry="9" fill="#df6980" stroke="#9b2b4a" stroke-width="1"/></g>
  </defs>
  <g transform="translate(160 144) scale(1.08 .89)">{@render bowl()}</g>
  <g transform="translate({100*exit} {-10-58*exit}) scale(1 .99)" opacity={1-exit}><BoxGrater/></g>
  {#each queue as [x,y],i (y)}
    {@const f=part(t-i)}
    {@const reach=ease(f,.015,.15)}
    {@const work=3*part(f,.15,.86)}
    {@const pass=Math.min(2,Math.floor(work))}
    {@const cycle=work-pass}
    {@const cut=ease(cycle,.02,.66)}
    {@const slide=cut-ease(cycle,.7,.98)}
    {@const edge=mix(27,-22,(pass+cut)/3)}
    {#if edge>-22}
      <clipPath id="{id}-rub{i}"><rect x="-23" y="-31" width={edge+23} height="62"/></clipPath>
      <g transform="translate({mix(x,170-16*slide-.79*edge,reach)} {mix(y,52+62*slide,reach)}) scale(.79)"><use href="#{id}-root" clip-path="url(#{id}-rub{i})"/></g>
    {/if}
  {/each}
  {#each strands as s (s.i)}
    {@const i=s.i%26}
    {@const when=Math.floor(s.i/26)+.15+(.71/3)*(Math.floor(i/9)+.09+.52*(i%9)/9)}
    {@const fall=part(t,when,when+.16)}
    {#if fall>0}<g transform="translate({mix(149+s.i%7,160+54*s.x,fall)} {mix(128,144+10*s.y-7*(1-s.x*s.x),fall*fall)}) rotate({mix(62,s.angle,fall)})">{@render shred(s.i)}</g>{/if}
  {/each}
{/snippet}

{#snippet chopMint()}
  {@const rows=tops.length-1}
  {@const cols=lefts.length-1}
  {@const along=rows*part(p,.035,.43)}
  {@const across=cols*part(p,.47,.94)}
  {@render board()}
  <defs>
    <g id="{id}-mint">{#each mintLeaves as [x,y,a] (x)}<g transform="translate({x} {y}) rotate({a})">{@render mint()}</g>{/each}</g>
  </defs>
  {#each tops as top,r (top)}
    {@const bottom=rowEdges[r+1]}
    {@const dy=(r-rows/2)*2.1*ease(along,Math.min(r,rows-1)+.64,Math.min(r,rows-1)+.83)}
    {@const hit=.10+.55*(bottom+dy-89)/70}
    {@const done=Math.max(0,Math.min(cols,Math.floor(across+1-hit)))}
    {#if done<cols}
      <clipPath id="{id}-uncut{r}"><rect x={colEdges[done]} y={top} width={colEdges[cols+1]-colEdges[done]} height={bottom-top}/></clipPath>
      <g transform="translate(0 {dy})"><use href="#{id}-mint" clip-path="url(#{id}-uncut{r})"/></g>
    {/if}
    {#each lefts as left,c (left)}
      {#if c<done || done===cols}
        {@const right=colEdges[c+1]}
        {@const at=Math.min(c,cols-1)+hit}
        {@const loose=ease(across,at,at+.18)}
        {@const dx=((c-cols/2)*2.9+((r+2*c)%3-1)*3)*loose}
        {@const drop=((r-rows/2)*2.3+((3*r+c)%5-2)*2.1)*loose}
        <clipPath id="{id}-mince{r}-{c}"><rect x={left} y={top} width={right-left} height={bottom-top}/></clipPath>
        <g transform="translate({dx} {dy+drop}) rotate({((5*r+3*c)%11-5)*9*loose} {(left+right)/2} {(top+bottom)/2})"><use href="#{id}-mint" clip-path="url(#{id}-mince{r}-{c})"/></g>
      {/if}
    {/each}
  {/each}
  {#if p<.46}
    {@const n=Math.min(rows-1,Math.floor(along))}
    {@const f=along-n}
    {@const reset=ease(f,.69,1)}
    <g opacity={1-ease(p,.43,.46)}><ChefKnife transform="translate({116+86*(part(f,.08,.64)-reset)} {mix(rowEdges[n+1],rowEdges[Math.min(rows,n+2)],reset)-10*Math.sin(Math.PI*reset)}) rotate(-162) scale(.54) translate(48 22)"/></g>
  {:else if p<.98}
    {@const n=Math.min(cols-1,Math.floor(across))}
    {@const f=across-n}
    <g opacity={ease(p,.46,.47)-ease(p,.94,.98)}><ChefKnife transform="translate({mix(colEdges[n+1],colEdges[Math.min(cols,n+2)],ease(f,.81,1))} {89+70*(part(f,.10,.65)-ease(f,.68,.94))}) rotate(-103) scale(.59) translate(48 22)"/></g>
  {/if}
{/snippet}

{#if step===2}{@render peel()}{:else if step===3}{@render trim()}{:else if step===4}{@render grate()}{:else if step===14}{@render chopMint()}{/if}
