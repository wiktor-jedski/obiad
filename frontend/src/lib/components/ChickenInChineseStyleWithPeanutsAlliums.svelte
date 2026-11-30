<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, sieve, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { shower, towel } from './RatatouilleFood.svelte';

  let {step,progress:p}: {step:number;progress:number} = $props();
  const id=$props.id();
  const bulbs=[81,148,215], bounds=[-20,-10,-5,0,5,10,20];
  const cutStart=248, cutEnd=40;
  const lanes=[0,-10,-5,10,5];
  const shallotShape='M-32 -1 Q-26 -2 -22 -7 Q-13 -19 6 -16 Q23 -16 28 -6 Q31 0 27 9 Q18 18 2 17 Q-15 17 -23 7 Q-26 3 -32 2Z';
  const edges=[-1,31,62,93,124,155,192], stalks=[110,135];

  function opening(clock:number, pass:number, x:number) {
    const contact=.08+.64*(cutStart-(x-32))/(cutStart-cutEnd);
    return ease(clock-pass,contact,contact+.13);
  }
</script>

{#snippet shallotPrep()}
  {@const peelTime=3*part(p,.018,.25)}
  {@const clock=5*part(p,.27,.965)}
  {@const pass=Math.min(4,Math.floor(clock))}
  {@const f=clock-pass}
  {@const tipX=mix(cutStart,cutEnd,part(f,.08,.72))}
  {@render board()}
  <defs>
    <g id="{id}-bulb" stroke="#ad7f8e" stroke-width="1.3">
      <path d={shallotShape} fill="#eed6d7" />
      <path d="M-24 -2 Q-6 -15 20 -9 M-23 1 Q-4 -6 22 -3 M-23 3 Q-7 11 22 6 M-13 9 Q5 15 19 10" fill="none" stroke="#ce9faa" />
      <path d="M25 -3 Q30 -1 26 5 M-16 -7 Q-1 -15 13 -12" fill="none" stroke="#ffebdc" stroke-width="1.9" />
    </g>
    <clipPath id="{id}-flesh"><path d={shallotShape}/></clipPath>
    {#each bounds.slice(0,-1) as edge,b (edge)}
      <clipPath id="{id}-sliver{b}"><rect x="-34" y={edge} width="66" height={bounds[b+1]-edge} /></clipPath>
    {/each}
  </defs>
  {#each bulbs as x,i (x)}
    {@const peeled=ease(peelTime-i,.17,.82)}
    {@const split=opening(clock,0,x)}
    <g transform="translate({x} 122)">
      {#each bounds.slice(0,-1) as edge,b (edge)}
        {@const dir=b<3?-1:1}
        {@const gap=dir*(5*split+(b===0?5*opening(clock,1,x):0)+(b<=1?5*opening(clock,2,x):0)+(b===5?5*opening(clock,3,x):0)+(b>=4?5*opening(clock,4,x):0))}
        <g transform="translate(0 {gap})" clip-path="url(#{id}-sliver{b})">
          <use href="#{id}-bulb" />
          <g clip-path="url(#{id}-flesh)" stroke="#a57889" stroke-width="1.6">
            {#each lanes as lane,k (lane)}
              {@const swept=part(clock-k,.08,.72)}
              {#if swept>0}<path d="M30 {lane} H{Math.min(30,Math.max(-33,mix(cutStart,cutEnd,swept)-x))}" />{/if}
            {/each}
          </g>
        </g>
      {/each}
      {#if peeled<1}
        <g transform="translate({23*peeled} {31*peeled}) rotate({-34*peeled}) scale(1 {1-.78*peeled})" opacity={1-ease(peeled,.76,1)}>
          <path d={shallotShape} fill={i===1?'#b27355':'#ac6755'} stroke="#89553f" />
          <path d="M-29 -1 Q-8 -15 16 -12 M-25 1 Q-3 -5 22 -4 M-23 3 Q2 14 22 7" fill="none" stroke="#d49b76" stroke-width="1.5" />
          <path d="M27 -4 l6 -4 m-6 7 7 -1 m-7 4 5 2" stroke="#9b7550" fill="none" />
        </g>
      {/if}
    </g>
  {/each}
  {#if p<.27}
    {@const k=Math.min(2,Math.floor(peelTime))}
    {@const f=peelTime-k}
    {@const lift=ease(f,.80,1)}
    <ChefKnife transform="translate({bulbs[k]-24+29*ease(f,.17,.82)+27*lift} {111+22*ease(f,.17,.82)-22*lift-22*(1-ease(f,.01,.17))-35*ease(p,.248,.27)}) rotate(-22) scale(.51) translate(48 22)" />
  {:else if p<.994}
    {@const raised=1-ease(f,.005,.08)+ease(f,.72,.83)}
    {@const returnToStart=ease(f,.81,1)}
    {@const y=122+lanes[pass]+(pass?5*Math.sign(lanes[pass]):0)}
    <g opacity={1-ease(p,.966,.994)}><ChefKnife transform="translate({mix(tipX,cutStart,returnToStart)} {y-35*raised}) rotate(-5) scale(.52) translate(48 22)" /></g>
  {/if}
{/snippet}

{#snippet stalk(i:number)}
  <g stroke="#668356" stroke-width="1.4">
    <path d="M1 -1 Q0 -7 10 -7 Q19 -8 33 -4 L91 -5 Q134 -9 187 -13 Q175 -8 144 -4 L93 2 L32 3 Q16 9 6 6 Q1 5 1 -1Z" fill="url(#{id}-stem)" />
    <path d="M78 -1 Q116 -3 144 1 Q165 4 183 {i?0:-2} Q164 7 139 5 Q108 3 82 3Z" fill="#75a458" />
    <path d="M8 -2 q7 -3 18 -1" stroke="#fff6da" fill="none" stroke-width="2" />
  </g>
{/snippet}

{#snippet greenPrep()}
  {@const rinse=step===6}
  {@const change=rinse?ease(p,.44,.60):1}
  {@const faucetX=85+144*ease(p,.065,.37)}
  {@const clock=rinse?0:part(p,.03,.94)*5}
  {@const k=Math.min(4,Math.floor(clock))}
  {@const f=clock-k}
  <g transform="translate({320*(1-change)} 0)">{@render board()}</g>
  {#if change<1}<g transform="translate({146-320*change} 129) scale(1.48 1)">{@render sieve()}</g>{/if}
  <defs>
    <linearGradient id="{id}-stem"><stop stop-color="#f6f1d5"/><stop offset=".23" stop-color="#dce6b8"/><stop offset=".51" stop-color="#87b16a"/><stop offset="1" stop-color="#4d8c50"/></linearGradient>
    {#each stalks as y,i (y)}<g id="{id}-stem{i}">{@render stalk(i)}</g>{/each}
  </defs>
  {#each stalks as y,i (y)}
    {@const contact=i===0?.37:.64}
    {@const done=k+Number(f>=contact)}
    <g transform="translate(64 {y+(i?0:12)*(1-change)-12*Math.sin(change*Math.PI)})">
      {#if done<5}
        <clipPath id="{id}-uncut{i}"><rect x={edges[done]} y="-17" width={194-edges[done]} height="34" /></clipPath>
        <g clip-path="url(#{id}-uncut{i})"><use href="#{id}-stem{i}" /></g>
      {/if}
      {#each edges.slice(0,-1) as left,j (left)}
        {#if j<done || done===5}
          {@const sep=ease(clock-Math.min(j,4),contact,contact+.23)}
          {@const dx=j===5?5*sep:-(5-j)*4.1*sep}
          <clipPath id="{id}-coarse{i}-{j}"><rect x={left} y="-16" width={edges[j+1]-left} height="29" /></clipPath>
          <g transform="translate({dx} {(j%2?2:-2)*sep}) rotate({(j%2?3:-3)*sep} {(left+edges[j+1])/2} 0)">
            <g clip-path="url(#{id}-coarse{i}-{j})"><use href="#{id}-stem{i}" /></g>
            {#if j>0}<ellipse cx={left+.8} cy={j<4?-.5:-6} rx="1.25" ry={j<4?3.1:2.5} fill={j<3?'#dce4b5':'#9dbf7b'} stroke="#638455" stroke-width=".8" />{/if}
          </g>
        {/if}
      {/each}
      {#if rinse}
        {#each [23,65,112,148] as x,j (x)}
          {@const wet=ease(p,.025,.06)*ease(faucetX,64+x-8,64+x+2)}
          {@const dry=j<2?ease(p,.71,.745):ease(p,.89,.92)}
          <ellipse cx={x} cy={j%2?-1:-3} rx="3.1" ry="1.7" fill="#cae7dd" stroke="none" opacity={wet*(1-dry)} />
        {/each}
      {/if}
    </g>
  {/each}
  {#if rinse && p<.49}
    <g opacity={1-ease(p,.43,.49)}>{@render shower(faucetX,39,87,ease(p,.005,.06)-ease(p,.39,.45))}</g>
  {:else if rinse}
    {@const press=ease(p,.62,.725)-ease(p,.79,.84)+ease(p,.84,.9)-ease(p,.925,.975)}
    <g transform="translate({119+74*ease(p,.765,.865)} {63+61*press}) rotate(-4) scale(1 1.08)" opacity={ease(p,.58,.64)-ease(p,.94,.995)}>{@render towel(.5*ease(p,.71,.745)+.5*ease(p,.89,.92))}</g>
  {:else if p<.99}
    {@const tipY=f<.37?mix(85,110,ease(f,.035,.37)):f<.64?mix(110,135,part(f,.37,.64)):mix(135,85,ease(f,.66,.85))}
    <g opacity={1-ease(p,.94,.99)}><ChefKnife transform="translate({64+mix(edges[k+1],edges[Math.min(k+2,5)],ease(f,.86,1))} {tipY}) rotate(-91) scale(.59) translate(48 22)" /></g>
  {/if}
{/snippet}

{#if step===5}{@render shallotPrep()}{:else}{@render greenPrep()}{/if}
