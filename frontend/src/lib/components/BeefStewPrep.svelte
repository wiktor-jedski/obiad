<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { whole, shower, towel } from './RatatouilleFood.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { roast, cube, carrot, carrotShape, kettle } from './BeefStewFood.svelte';
  let {step, progress: p}: {step: number; progress: number} = $props();
  const id = $props.id();
  const beefEdges = [76,111,144,177,210,242];
  const carrotEdges = [-2,22,44,66,88,110,130,142];
  const garlicEdges = [-26,-11,0,10,26];
</script>

{#snippet meatBoard()}
  <path d="M56 77 H263 Q270 77 272 85 L293 156 Q297 170 283 170 H38 Q25 170 29 157 L48 84 Q50 77 56 77Z" fill="#af7064" />
  <path d="M57 83 H260 Q264 83 266 89 L286 154 Q288 162 279 162 H42 Q35 162 37 155 L55 87Z" fill="#cb9583" stroke="#985f55" stroke-width="1.5" />
  <rect x="255" y="146" width="18" height="6" rx="3" fill="#784c44" stroke="none" />
{/snippet}

{#snippet patDry()}
  {@const touch = ease(p,.06,.24)-ease(p,.31,.43)+ease(p,.47,.61)-ease(p,.68,.86)}
  {@const next = ease(p,.34,.47)}
  {@render meatBoard()}{@render roast()}
  {#each [[100,102],[124,116],[143,101],[174,110],[200,100],[216,117]] as xy,i (xy)}
    <path d="M-3 -1 q1 -2 3 -2 q3 0 4 2 q-3 3 -7 0Z" fill="#fbe3c9" stroke="none" opacity={1-ease(p,i<3 ? .19 : .57,i<3 ? .28 : .66)} transform="translate({xy[0]} {xy[1]})" />
  {/each}
  <g transform="translate({116+81*next+38*ease(p,.77,.97)} {52+54*touch-22*ease(p,.77,.97)}) rotate({-4+8*next}) scale(.89 {1.19-.26*touch})">
    {@render towel(ease(p,.2,.29)*.6+ease(p,.57,.67)*.4)}
  </g>
{/snippet}

{#snippet cubing()}
  {@const clock = 5*part(p,.035,.92)}
  {@const pass = Math.min(4,Math.floor(clock))}
  {@const f = clock-pass}
  {@const split = ease(clock,.66,.91)}
  {@render meatBoard()}
  {#each [0,1] as r (r)}
    {@const contact = r ? .56 : .35}
    {@const done = Math.max(0, Math.min(4, Math.floor(clock-contact)))}
    {#if done<4}
      <clipPath id="{id}-strip{r}"><rect x={beefEdges[done]} y={r ? 111 : 78} width={242-beefEdges[done]} height={r ? 40 : 33} /></clipPath>
      <g transform="translate(0 {(r ? 4 : -5)*split})">
        <g clip-path="url(#{id}-strip{r})">{@render roast()}</g>
        {#if !r && split>0}<path d="M{Math.max(81,beefEdges[done])} 111 H235 L232 117 H{Math.max(82,beefEdges[done])}Z" fill="#a5534a" stroke="#88483f" stroke-width="1.2" opacity={split} />{/if}
      </g>
    {/if}
    {#each beefEdges.slice(1) as right,c (right)}
      {#if c<done || done===4}
        {@const free = ease(clock,1+Math.min(c,3)+contact,1+Math.min(c,3)+contact+.32)}
        {@const cx = (right+beefEdges[c])/2+(c-2)*4*free}
        <g transform="translate({cx} {(r ? 132 : 97)+(r ? 3 : -2)*free+(c%2 ? 2 : -1)*free}) rotate({((c*7+r*3)%17-8)*free}) scale(1.07 .91)">{@render cube(0)}</g>
      {/if}
    {/each}
  {/each}
  {#if pass===0}
    {@const sweep = ease(f,.08,.66)}
    <g opacity={1-ease(f,.80,1)}><ChefKnife transform={`translate(${82+153*sweep} ${111-15*(1-ease(f,0,.15))}) scale(-.58 .58) translate(48 22)`} /></g>
  {:else if p<.98}
    {@const down = ease(f,.07,.63)-ease(f,.64,.85)}
    <g opacity={ease(clock,1,1.08)-ease(p,.92,.98)}><ChefKnife transform={`translate(${mix(beefEdges[pass],beefEdges[Math.min(4,pass+1)],ease(f,.85,1))} ${86+62*down}) rotate(-104) scale(.61) translate(48 22)`} /></g>
  {/if}
{/snippet}

{#snippet clovePrep(t: number, peel: boolean, n: number)}
  {@const cuts = part(t,.04,.96)*3}
  {@const k = Math.min(2,Math.floor(cuts))}
  {@const f = cuts-k}
  {@const done = k+Number(f>=.5)}
  <g transform="translate(73 129) scale(.91)">
    {#if peel || done<3}
      <clipPath id="{id}-clove{n}"><rect x={peel ? -26 : garlicEdges[done]} y="-35" width="56" height="58" /></clipPath>
      <g clip-path="url(#{id}-clove{n})">{@render whole('garlic')}</g>
    {/if}
    {#if peel}
      {#each [0,1] as side (side)}
        {@const lift = ease(t,side*.4+.05,side*.4+.55)}
        <g transform="translate({(side ? 31 : -22)*lift} {11*lift-10*Math.sin(lift*Math.PI)}) rotate({(side ? 39 : -35)*lift})">
          <path d={side===0 ? 'M-6 -30 Q-5 -23 -17 -16 Q-32 -2 -17 13 Q-9 19 -5 14 Q-15 0 -7 -12Z' : 'M-6 -30 Q9 -28 18 -13 Q26 2 17 10 Q7 18 -4 15 Q-16 0 -6 -15Z'} fill={side ? '#caa993' : '#b99180'} stroke="#997562" stroke-width="1.3" />
          <path d={side ? 'M-2 -23 Q16 -8 12 6' : 'M-10 -15 Q-22 -1 -14 10'} stroke="#f2d6c1" fill="none" />
        </g>
      {/each}
      {#if t>0 && t<.96}<ChefKnife transform={`translate(${-9+24*ease(t,.04,.5)} ${-20+24*ease(t,.36,.83)}) rotate(-46) scale(.43) translate(48 22)`} />{/if}
    {:else}
      {#each [0,1,2,3] as c (c)}
        {#if c<done || done===3}
          {@const split = ease(cuts-Math.min(c,2),.5,.87)}
          {#each [0,1,2,3,4,5] as j (j)}
            <path d="M-2.5 -1.7 l3.6 -1.1 2.2 2.9 -3.4 1.8Z" transform="translate({garlicEdges[c]+5+j%2*4.8+(c-1.6)*2.5*split} {-6+Math.floor(j/2)*7.5+(j%2 ? 1 : -1)*split}) rotate({j*31})" fill="#fff1cd" stroke="#a78b63" stroke-width="1" />
          {/each}
        {/if}
      {/each}
      {#if t>.01 && t<.99}<ChefKnife transform={`translate(${mix(garlicEdges[k+1],garlicEdges[Math.min(3,k+2)],ease(f,.81,1))} ${-20+34*(ease(f,.05,.5)-ease(f,.57,.82))}) rotate(-103) scale(.54) translate(48 22)`} />{/if}
    {/if}
  </g>
{/snippet}

{#snippet aromatics()}
  {#each [0,1] as i (i)}
    {@const t = part(p,i*.18,.8+i*.18)}
    <g transform="translate({i ? 84 : 1} {i ? 61 : -23}) scale(.69)">
      <OnionPrep action={step===3 ? 'peel' : 'dice'} progress={part(t,0,.7)} />
      {@render clovePrep(part(t,.62,1),step===3,i)}
    </g>
  {/each}
{/snippet}

{#snippet washPeel()}
  {@const running = ease(p,.025,.07)-ease(p,.25,.32)}
  {@const passes = 4*part(p,.34,.97)}
  {@const current = Math.min(3,Math.floor(passes))}
  {@const phase = passes-current}
  {@render board()}
  {#each [0,1] as i (i)}
    <g transform="translate(90 {102+i*38})">
      {@render carrot()}
      <clipPath id="{id}-skin{i}"><path d={carrotShape} /></clipPath>
      <g clip-path="url(#{id}-skin{i})">
        {#each [0,1] as j (j)}
          {@const peeled = ease(passes-(i*2+j),.06,.7)}
          <rect x={-2} y={j ? 0 : -18} width={142*(1-peeled)} height="18" fill={j ? '#da873f' : '#d87f39'} stroke="none" />
        {/each}
        {#each [0,1,2,3,4,5,6,7,8] as j (j)}
          <path d="M-3 0 q2 -2 5 -1 M4 2 l1 0" transform="translate({16+13*j} {j*9%14-7})" stroke="#936b46" stroke-width="1.7" opacity={1-ease(p,.05+.017*j,.11+.017*j)} />
        {/each}
      </g>
      {#each [0,1] as j (j)}
        {@const f = passes-(i*2+j)}
        {@const peeled = ease(f,.06,.7)}
        {@const loose = ease(f,.69,.93)}
        {#if peeled>0}<path d="M{132-125*peeled+13*loose} {j*5-3+18*loose} q{24*peeled} {-6*peeled} {32*peeled} {3*peeled} t{35*peeled} {2*peeled}" fill="none" stroke="#d5823a" stroke-width="3.5" />{/if}
      {/each}
    </g>
  {/each}
  {#if p<.34}{@render shower(111+107*ease(p,.03,.26),42,86,running)}{/if}
  {#if p>.31 && p<.99}
    {@const reset = ease(phase,.72,1)}
    <g transform="translate({222-125*(ease(phase,.06,.7)-reset)} {98+Math.floor(current/2)*38+(current%2)*5-12*Math.sin(reset*Math.PI)}) rotate(7) scale(1.05)" opacity={ease(p,.31,.35)-ease(p,.95,.99)}>{@render peeler()}</g>
  {/if}
{/snippet}

{#snippet thickRounds()}
  {@const clock = part(p,.03,.94)*6}
  {@const k = Math.min(5,Math.floor(clock))}
  {@const f = clock-k}
  {@render board()}
  {#each [0,1] as r (r)}
    {@const contact = r ? .51 : .28}
    {@const done = k+Number(f>=contact)}
    <g transform="translate(90 {102+38*r})">
      {#each carrotEdges.slice(0,-1) as left,i (left)}
        {#if i<=done}
          {@const right = i===done ? 142 : carrotEdges[i+1]}
          {@const split = ease(clock-Math.min(i,5),contact,contact+.36)}
          <clipPath id="{id}-round{r}-{i}"><rect x={left} y="-19" width={right-left} height="38" /></clipPath>
          {@const end = i===6}
          {@const edge = end ? left : right}
          {@const ry = 2+Math.min(1,edge/108)*11.3}
          {@const rx = 1.6+ry*.75*split}
          <g transform="translate({end ? 20*split : -(6-i)*4.7*split} {(i%2 ? -3.4 : 3.4)*split}) rotate({(i%2 ? 13 : -18)*split} {edge} 0)">
            <g clip-path="url(#{id}-round{r}-{i})">{@render carrot()}</g>
            {#if i<done || (end && done===6)}
              <ellipse cx={edge} cy=".1" {rx} {ry} fill="#f6af5b" stroke="#a75e31" stroke-width="1.4" />
              <ellipse cx={edge} cy=".1" rx={rx*.48} ry={ry*.52} fill="#e18534" stroke="none" />
            {/if}
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if p<.99}<g opacity={1-ease(p,.94,.99)}><ChefKnife transform={`translate(${90+mix(carrotEdges[k+1],carrotEdges[Math.min(6,k+2)],ease(f,.84,1))} ${90+62*(ease(f,.02,.51)-ease(f,.58,.83))}) rotate(-104) scale(.66) translate(48 22)`} /></g>{/if}
{/snippet}

{#if step===1}{@render patDry()}
{:else if step===2}{@render cubing()}
{:else if step===3 || step===4}{@render aromatics()}
{:else if step===5}{@render washPeel()}
{:else if step===6}{@render thickRounds()}
{:else if step===7}
  {@const heat = ease(p,.08,.9)}
  <g transform="translate(165 104) scale(1.25)">
    <path d="M-51 44 Q-25 37 41 41 Q51 42 51 49 L50 54 Q1 65 -52 54Z" fill="#434e52" />
    <path d="M47 54 q21 12 46 3" fill="none" stroke="#7c8784" stroke-width="3.2" /><circle cx="33" cy="50" r="2.3" fill={heat>.1 ? '#ef9d4c' : '#6f7473'} />
    {@render kettle(1,heat,p,`${id}-kettle`)}
  </g>
{/if}
