<svelte:options namespace="svg" />

<script lang="ts">
  import PotatoPrep from './BakedChickenDrumsticksWithPotatoesVegetables.svelte';
  import CarrotPrep from './BeefStewPrep.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { carrot, carrotShape } from './BeefStewFood.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { turnip, turnipCube } from './FlemishHutsepotFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const cloves=[172,218,263];
  const cellsX=[-24,-6,6,24];
  const cellsY=[-32,-9,4,19];
  const rows=[-38,-10,12,38];
  const cols=[-45,-14,14,45];
  const strips=[0,1,2];
  const roots=[{x:60,y:99,s:.79},{x:58,y:133,s:.82},{x:230,y:114,s:.88}];
</script>

{#snippet alliums()}
  {@const peel=3*part(p,.01,.36)}
  {@const slit=2*part(p,.38,.55)}
  {@const chop=6*part(p,.56,.94)}
  <g transform="translate(136 16) scale(.57 .84)">{@render board()}</g>
  <g transform="translate(-12 14) scale(.55 .86)">
    <OnionPrep action={p<.34?'peel':'dice'} progress={p<.34?part(p,0,.33):part(p,.34,.92)}/>
  </g>
  <defs><g id="{id}-clove">{@render whole('garlic')}</g></defs>
  {#each cloves as x,h (x)}
    {@const skin=ease(peel-h,.06,.87)}
    <g transform="translate({x} 122) scale(.72)">
      {#each strips as r (r)}
        {@const splitAt=Math.min(r,1)+(x-172+18)/132*.70+.12}
        {@const split=ease(slit,splitAt,splitAt+.14)}
        {#each strips as c (c)}
          {@const contact=h*2+Math.min(c,1)+.30+r*.11}
          {@const freed=ease(chop,contact,contact+.30)}
          <clipPath id="{id}-bit{h}{r}{c}"><rect x={cellsX[c]} y={cellsY[r]} width={cellsX[c+1]-cellsX[c]} height={cellsY[r+1]-cellsY[r]} /></clipPath>
          <g transform="translate({(c-1)*7*freed} {(r-1)*(3*split+4*freed)})">
            {#if freed<1}<g clip-path="url(#{id}-bit{h}{r}{c})" opacity={1-freed}><use href="#{id}-clove" /></g>{/if}
            {#if freed>0}
              {@const seed=h*9+r*3+c}
              <g transform="translate({(cellsX[c]+cellsX[c+1])/2+((seed*7)%11-5)*freed} {(cellsY[r]+cellsY[r+1])/2+((seed*5)%9-4)*freed}) rotate({((seed*29)%91-45)*freed}) scale({r===0&&c!==1?.55:.85})" opacity={freed}>
                <path d="m-7 -4 7 -3 7 3 -1 8 -8 2 -6 -3Z" fill="#ede0ba" stroke="#a48e67" stroke-width="1.3"/>
                <path d="m-7 -4 7 -3 7 3 -7 4Z" fill="#fff3d4" stroke="#bdab82" stroke-width="1"/>
              </g>
            {/if}
          </g>
        {/each}
      {/each}
      {#each [-1,1] as side (side)}
        <g transform="translate({side*14*skin} {-34*skin}) rotate({side*28*skin})" opacity={1-ease(p,.34,.39)}>
          <path d={side<0?'M-6 -30 Q-5 -23 -17 -16 Q-32 -2 -17 13 Q-9 19 -5 14 Q-15 0 -7 -12Z':'M-6 -30 Q9 -28 18 -13 Q26 2 17 10 Q7 18 -4 15 Q-16 0 -6 -15Z'} fill={side<0?'#c29884':'#dec1a9'} stroke="#a07f6b" stroke-width="1.3" />
          <path d={side<0?'M-10 -15 Q-22 -1 -14 10':'M-2 -23 Q16 -8 12 6'} stroke="#f2d9bf" fill="none" stroke-width="1.4" />
        </g>
      {/each}
      {#if peel>h && peel<h+1}<ChefKnife transform="translate({-9+13*skin} {-4-33*skin}) rotate(-52) scale(.46) translate(48 22)" />{/if}
    </g>
  {/each}
  {#if p>=.38 && p<=.55}
    {@const k=Math.min(1,Math.floor(slit))}
    {@const f=slit-k}
    <g opacity={ease(f,0,.06)-ease(f,.85,1)}><ChefKnife transform="translate({mix(153,282,part(f,.08,.82))} {122+.72*cellsY[k+1]-18*ease(f,.82,1)}) scale(-.50 .50) translate(48 22)" /></g>
  {:else if p>=.56 && p<.98}
    {@const k=Math.min(5,Math.floor(chop))}
    {@const nx=Math.min(5,k+1)}
    {@const f=chop-k}
    {@const cutX=(n:number)=>cloves[Math.floor(n/2)]+.72*cellsX[1+n%2]}
    <g opacity={1-ease(p,.94,.98)}><ChefKnife transform="translate({mix(cutX(k),cutX(nx),ease(f,.8,1))} {92+48*(ease(f,.08,.55)-ease(f,.60,.82))}) rotate(-104) scale(.52) translate(48 22)" /></g>
  {/if}
{/snippet}

{#snippet peelGarden()}
  {@const clock=9*part(p,.015,.965)}
  {@render board()}
  {#each roots as v,i (v)}
    {@const bulb=i===2}
    {@const left=bulb?-45:-2}
    {@const right=bulb?45:142}
    {@const high=bulb?-37:-16}
    {@const band=bulb?25:11}
    <g transform="translate({v.x} {v.y}) scale({v.s})">
      {#if bulb}{@render turnip()}{:else}{@render carrot()}{/if}
      {#each strips as j (j)}
        {@const f=clock-i*3-j}
        {@const sweep=ease(f,.04,.68)}
        {@const end=mix(right,left,sweep)}
        {@const drop=ease(f,.68,.94)}
        {@const y=high+band*(j+.5)}
        {#if sweep<1}
          <clipPath id="{id}-peel{i}{j}"><rect x={left} y={high+j*band} width={end-left} height={band+.1}/></clipPath>
          <g clip-path="url(#{id}-peel{i}{j})">
            {#if bulb}{@render turnip(true)}{:else}<path d={carrotShape} fill="#c78243" stroke="#a26937" /><path d="M34 -3 l3 5 M67 -9 l5 8 m13 2 2 4 m15 -16 3 6 m12 0 2 5" fill="none" stroke="#a86b35"/>{/if}
          </g>
        {/if}
        {#if sweep>0}<g transform="translate({mix(end,bulb?-28+j*10:13+j*18,drop)} {mix(y,bulb?42-j*2:15+j*2,drop)}) rotate({-17+22*drop})"><path d="M0 0 q5 8 12 2 t16 2 q3 4 8 0" pathLength="1" stroke-dasharray="{sweep} 2" stroke={bulb?(j===0?'#a48191':'#c6af8a'):'#bb773b'} fill="none" stroke-width="3.5" /></g>{/if}
        {#if f>=0 && f<1}<g transform="translate({end} {y-13*(1-ease(f,0,.04)+ease(f,.72,1))}) rotate(-70)">{@render peeler()}</g>{/if}
      {/each}
    </g>
  {/each}
{/snippet}

{#snippet cubeTurnip()}
  {@const slit=2*part(p,.035,.43)}
  {@const cross=2*part(p,.47,.94)}
  {@render board()}
  <defs><g id="{id}-turnip">{@render turnip()}</g></defs>
  <g transform="translate(158 118) scale(1.19)">
    {#each strips as r (r)}
      {@const slitAt=r===2?1.77:r+.77}
      {@const dy=(r-1)*7*ease(slit,slitAt,slitAt+.21)}
      {#each strips as c (c)}
        {@const at=Math.min(c,1)+[.30,.46,.61][r]}
        {@const free=ease(cross,at,at+.27)}
        {@const x=(cols[c]+cols[c+1])/2}
        {@const y=(rows[r]+rows[r+1])/2}
        <clipPath id="{id}-block{r}{c}"><rect x={cols[c]} y={rows[r]} width={cols[c+1]-cols[c]} height={rows[r+1]-rows[r]} /></clipPath>
        <g transform="translate({(c-1)*12*free} {dy+(r-1)*3*free})">
          {#if free<1}<use href="#{id}-turnip" clip-path="url(#{id}-block{r}{c})" opacity={1-free}/>{/if}
          {#if free>0}<g transform="translate({x} {y}) rotate({((r*3+c)*4-13)*free}) scale({c===1?1.16:.98} {r===1?1:.87})" opacity={free}>{@render turnipCube()}</g>{/if}
        </g>
      {/each}
    {/each}
  </g>
  {#if p<.45}
    {@const k=Math.min(1,Math.floor(slit))}
    {@const f=slit-k}
    <g opacity={1-ease(f,.84,1)}><ChefKnife transform="translate({mix(103,214,ease(f,.07,.78))} {118+1.19*rows[k+1]-23*(1-ease(f,.01,.07)+ease(f,.80,1))}) scale(-.59 .59) translate(48 22)" /></g>
  {:else if p<.99}
    {@const k=Math.min(1,Math.floor(cross))}
    {@const f=cross-k}
    <g opacity={ease(p,.45,.47)-ease(p,.94,.99)}><ChefKnife transform="translate({158+1.19*mix(cols[k+1],cols[Math.min(2,k+2)],ease(f,.85,1))} {74+92*(ease(f,.05,.63)-ease(f,.68,.85))}) rotate(-104) scale(.52) translate(48 22)" /></g>
  {/if}
{/snippet}

{#if step===1}
  <g transform="translate(9 11) scale(.87)"><PotatoPrep step={p<.42?9:10} progress={p<.42?.445*part(p,0,.42):part(p,.42,.99)}/></g>
{:else if step===2}{@render alliums()}
{:else if step===5}{@render peelGarden()}
{:else if step===6}<CarrotPrep step={6} progress={p}/>
{:else if step===7}{@render cubeTurnip()}{/if}
