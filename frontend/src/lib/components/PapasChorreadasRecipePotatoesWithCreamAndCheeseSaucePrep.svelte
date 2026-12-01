<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { tomato, chunk } from './RatatouilleFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { potato, peeledBand } from './PapasChorreadasRecipePotatoesWithCreamAndCheeseSauceFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const boardSites=[[72,99],[128,96],[184,99],[241,96],[247,140],[187,140],[128,141],[69,139]];
  const tomatoSites=[[94,118],[198,130]];
  const xs=[-45,-19,1,21,45], ys=[-30,-8,8,30];
  const strips=ys.slice(0,-1), dice=xs.slice(0,-1);
  const rows=[102,123,144];
  const edges=[-85,-42,0,42,87];
  const pieces=edges.slice(0,-1);
  function bar(f:number) {
    const down=ease(f,.04,.65);
    return [3-10*Math.sin(down*Math.PI*.72),-17+34*down];
  }
</script>

{@render board()}
{#if step===1}
  {@const t=8*part(p,.035,.94)}
  {@const n=Math.min(7,Math.floor(t))}
  {@const f=t-n}
  {@const move=ease(f,.70,1)}
  {@const next=boardSites[Math.min(7,n+1)]}
  {@const tip=bar(f)}
  {#each boardSites as xy,i (xy)}
    {@const cut=ease(t-i,.04,.65)}
    {@const loose=ease(t-i,.64,.96)}
    <g transform="translate({xy[0]} {xy[1]})">
      {@render potato(false)}
      {#if cut>0}
        <clipPath id="{id}-peeled-{i}"><rect x="-20" y="-18" width="40" height={1+34*cut} /></clipPath>
        <g clip-path="url(#{id}-peeled-{i})">{@render peeledBand()}</g>
        <g transform="translate({mix(bar(t-i)[0]+3,21,loose)} {mix(-17+34*cut,18,loose)-5*Math.sin(Math.PI*loose)}) rotate({-44*loose}) scale({Math.min(1,cut*4)})">
          <path d="M0 0 Q1 -6 6 -7 Q14 -10 12 -14 Q11 -17 7 -16 Q14 -21 16 -15 Q20 -7 10 -4 Q6 -2 6 1Z" fill="#b55e50" stroke="#844938" stroke-width="1" />
          <path d="M4 -2 Q5 -5 11 -7 Q17 -9 14 -14" fill="none" stroke="#e1ac81" stroke-width="1.3" />
        </g>
      {/if}
    </g>
  {/each}
  {#if p<1}
    {@const x=mix(boardSites[n][0]+tip[0],next[0]+3,move)}
    {@const y=mix(boardSites[n][1]+tip[1],next[1]-17,move)-13*Math.sin(Math.PI*move)}
    <g transform="translate({x} {y-16*(1-ease(p,0,.035))-28*ease(p,.94,1)}) rotate({-8-12*move}) translate(-2 -3.4)" opacity={1-ease(p,.945,1)}>{@render peeler()}</g>
  {/if}
{:else if step===4}
  <defs><g id="{id}-tomato" transform="scale(1.38 1.16)">{@render tomato(0)}</g></defs>
  {#each tomatoSites as xy,i (xy)}
    {@const q=part(2*p-i)}
    {@const along=2*part(q,.03,.40)}
    {@const across=3*part(q,.44,.95)}
    {@const split=Math.min(2,Math.floor(along+.33))}
    <g transform="translate({xy[0]} {xy[1]})">
      {#each strips as y,r (y)}
        {#if r<=split}
          {@const dy=(r-2)*2*ease(along,r+.67,r+.90)}
          {@const hit=.08+.59*(ys[r+1]+dy+34)/68}
          {@const count=Math.min(3,Math.floor(across+1-hit))}
          <g transform="translate(0 {dy})">
            {#if count<3}
              <clipPath id="{id}-tom-rest-{i}-{r}"><rect x={xs[count]} {y} width={45-xs[count]} height={(r===split?30:ys[r+1])-y}/></clipPath>
              <use href="#{id}-tomato" clip-path="url(#{id}-tom-rest-{i}-{r})"/>
            {/if}
            {#each dice as x,c (x)}
              {#if c<count || count===3}
                {@const at=Math.min(c,2)+hit}
                {@const away=ease(across,at,at+.24)}
                <g transform="translate({(x+xs[c+1])/2+(c-1.5)*5*away} {(y+ys[r+1])/2+(r-1)*3*away}) rotate({(r-c)*6*away})">{@render chunk('tomato')}</g>
              {/if}
            {/each}
          </g>
        {/if}
      {/each}
      {#if 2*p>=i && q<1}
        {#if q<.43}
          {@const k=Math.min(1,Math.floor(along))}
          {@const f=along-k}
          {@const reset=ease(f,.77,1)}
          <g opacity={(i?ease(q,0,.03):1)*(1-ease(q,.40,.43))}><ChefKnife transform="translate({44-89*(part(f,.08,.67)-reset)} {ys[k+1]-12*(1-ease(f,0,.08)+Math.sin(Math.PI*reset))+16*reset*(1-k)}) rotate(-15) scale(.55) translate(48 22)"/></g>
        {:else}
          {@const k=Math.min(2,Math.floor(across))}
          {@const f=across-k}
          <g opacity={ease(q,.43,.45)-ease(q,.95,.99)}><ChefKnife transform="translate({mix(xs[k+1],xs[Math.min(3,k+2)],ease(f,.85,1))} {-34+68*(part(f,.08,.67)-ease(f,.70,.85))}) rotate(-104) scale(.56) translate(48 22)"/></g>
        {/if}
      {/if}
    </g>
  {/each}
{:else if step===5}
  {@const t=3*part(p,.04,.94)}
  {@const n=Math.min(2,Math.floor(t))}
  {@const f=t-n}
  {@const y=85+75*(part(f,.055,.67)-ease(f,.72,.93))}
  <defs>
    <linearGradient id="{id}-stalk" x1="0" x2="1" gradientUnits="objectBoundingBox"><stop stop-color="#f7edc9"/><stop offset=".30" stop-color="#dde5af"/><stop offset=".55" stop-color="#89ad67"/><stop offset="1" stop-color="#4d8354"/></linearGradient>
    {#each rows as row,r (row)}
      <g id="{id}-onion-{r}">
        <path d="M-84 -1 Q-84 -6 -76 -6 Q-55 -4 -38 -3 Q-12 -4 9 -4 Q47 -6 83 {-9-r} Q87 {-8-r} 82 {-5-r} Q53 -1 16 1 Q-13 3 -37 3 Q-57 4 -73 6 Q-82 7 -84 2Z" fill="url(#{id}-stalk)" stroke="#637e50" stroke-width="1.2" />
        <path d="M-1 -3 Q23 -9 52 -9 L79 -13 Q66 -8 48 -6 L12 .3Z" fill="#72a45c" stroke="#547e4c" stroke-width="1.15" />
        <path d="M-77 -2 q16 -1 30 .5 M-31 0 l25 -1" fill="none" stroke="#f2efcc" stroke-width="1.5" />
      </g>
    {/each}
  </defs>
  {#each rows as row,r (row)}
    {@const hit=.055+.615*(row+5-85)/75}
    {@const done=Math.min(3,Math.floor(t)+(f>=hit && t<3?1:0))}
    <g transform="translate(164 {row})">
      {#if done<3}
        <clipPath id="{id}-rest-{r}"><rect x={edges[done]} y="-17" width={88-edges[done]} height="26" /></clipPath>
        <g clip-path="url(#{id}-rest-{r})"><use href="#{id}-onion-{r}" /></g>
      {/if}
      {#each pieces as x,c (x)}
        {#if c<done || done===3}
          {@const away=ease(t,Math.min(c,2)+hit,Math.min(c,2)+hit+.23)}
          <clipPath id="{id}-len-{r}-{c}"><rect {x} y="-17" width={edges[c+1]-x} height="26" /></clipPath>
          <g transform="translate({[-26,-16,-6,9][c]*away} {(c%2?1:-1)*1.8*away})">
            <g clip-path="url(#{id}-len-{r}-{c})"><use href="#{id}-onion-{r}" /></g>
            {#if c>0}<ellipse cx={x} cy={c===3?-1.5:0} rx="1.5" ry="2.6" fill={c===1?'#abbf87':'#527544'} stroke={c===1?'#f4efd3':'#a7c387'} stroke-width="1" />{/if}
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  <g opacity={1-ease(p,.94,.99)}><ChefKnife transform="translate({164+mix(edges[n+1],edges[Math.min(3,n+2)],ease(f,.83,1))} {y}) rotate(-104) scale(.59) translate(48 22)" /></g>
{/if}
