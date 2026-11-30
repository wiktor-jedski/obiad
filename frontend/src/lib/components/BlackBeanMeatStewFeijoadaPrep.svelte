<svelte:options namespace="svg" />
<script lang="ts">
  import { board, bowl, sieve, onionDie, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { pourWater } from './MejadraKitchen.svelte';
  import { bacon } from './ChickenGratinFood.svelte';
  import { bean, beans } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import ChefKnife from './ChefKnife.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const edges = [-34,-19,-6,7,20,34];
  // Longitudinal cut, followed by two perpendicular cuts on each strip.
  const knifeSites = [[101,107,-16],[138,95,-91],[172,95,-91],[127,136,-91],[161,136,-91]];
  const onionXs = [79,130,181];
  const cloveXs = [230,254];
  const chopXs = [71,87,122,138,173,189,226,232,237,250,256,261];
  const t = $derived(part(p,.035,.92)*(step===4 ? 4 : 5));
  const i = $derived(Math.min(step===4 ? 3 : 4, Math.floor(t)));
  const phase = $derived(t-i);
  const contact = $derived(i+Number(phase>=.54));
  const down = $derived(ease(phase,.1,.54)-ease(phase,.62,.91));
  const next = $derived(ease(phase,.84,1));
  const shift = (pass: number) => ease(t,pass+.54,pass+.92);
</script>

{#snippet soaking()}
  {@const fill = ease(p,.11,.44)}
  {@const night = ease(p,.44,.91)}
  <g transform="translate(153 115) scale(1.22 1.15)">
    {@render bowl()}
    <ellipse rx={63} ry={13.5} cy="0" fill="#b1c6b7" stroke="none" />
    {#each beans as b (b.i)}<g transform="translate({54*b.x} {9*b.y}) rotate({b.angle}) scale(.67)">{@render bean(b.i,night)}</g>{/each}
    {#if fill > 0}<ellipse rx={22+42*fill} ry={4+10*fill} fill={night > .5 ? '#927f91' : '#9dd2d3'} opacity=".55" stroke="none" /><path d="M-48 -3q13 -4 23 -4m44 15 15 -2" fill="none" stroke="#d5ded8" stroke-width="1.7" opacity={fill} />{/if}
  </g>
  {@render pourWater(part(p,0,.60),174,114)}
  {#if p > .36}
    <g transform="translate(79 49)" opacity={ease(p,.36,.48)}>
      <g opacity={1-ease(p,.69,.88)}><path d="M4 -16 Q-6 -7 0 3 Q6 12 16 8 C9 24 -14 17 -16 2 Q-18 -11 -4 -16Z" fill="#d5cba0" stroke="#8f8667" /><path d="M22 -13 v6 m-3 -3 h6 m-16 -12v4m-2 -2h4" stroke="#bcb48f" /></g>
      <g opacity={ease(p,.7,.9)}><circle r="11" fill="#efb858" stroke="#c58f44" />{#each [0,45,90,135,180,225,270,315] as a (a)}<path d="M0 -15v-4" transform="rotate({a})" stroke="#d9a64d" />{/each}</g>
    </g>
  {/if}
{/snippet}
{#snippet draining()}
  {@const tip = ease(p,.03,.27)-ease(p,.74,.92)}
  {@const leave = ease(p,.74,.96)}
  {@const x = 132+9*tip-145*leave}
  {@const y = 93-6*tip-28*leave}
  {@const a = tip*Math.PI/5}
  {@const flow = ease(p,.22,.31)-ease(p,.70,.81)}
  <path d="M31 153 Q33 179 56 184 H264 Q282 182 291 153 L277 143 H50Z" fill="#c7d4d1" stroke="#819693" />
  <path d="M46 156 Q55 174 72 176 H253 Q267 174 277 155Z" fill="#9cadaa" stroke="#a9bcb7" />
  <ellipse cx="198" cy="169" rx="17" ry="4.7" fill="#667a78" stroke="#cedad4" /><path d="M187 168h22m-17 3 2 -4m7 4 2 -4" stroke="#c2d0c8" stroke-width="1" />
  <g transform="translate(190 111) scale(.91)">{@render sieve()}</g>
  <g transform="translate({x} {y}) rotate({tip*36}) scale(.87) translate(-71 0)">
    {@render bowl()}
    {#if p<.76}<ellipse rx={64*(1-ease(p,.26,.76))} ry={13.7*(1-ease(p,.26,.76))} cx={63*ease(p,.26,.76)} fill="#877283" stroke="none" />{/if}
  </g>
  {#if flow>0}<g opacity={flow} fill="none"><path d="M{x} {y} Q159 {y+5} 172 110" stroke="#9b8598" stroke-width="6" /><path d="M182 144 q2 8 8 17 m8 -15 0 18 m9 -20 -6 15" stroke="#a68fa2" stroke-width="3" /><ellipse cx="198" cy="164" rx="15" ry="3" stroke="#b6a1b0" stroke-width="1.4" /></g>{/if}
  {#each beans as b (b.i)}
    {@const at=.27+.38*b.i/beans.length}
    {@const slide=ease(p,at-.14,at)}
    {@const drop=part(p,at,at+.135)}
    {@const dx=(-71+54*b.x)*.87*(1-slide)}
    {@const dy=9*b.y*.87*(1-slide)}
    <g transform="translate({mix(x+dx*Math.cos(a)-dy*Math.sin(a),190+43*b.x,drop)} {mix(y+dx*Math.sin(a)+dy*Math.cos(a),110+7*b.y,drop*drop)}) rotate({b.angle}) scale(.63)">{@render bean(b.i)}</g>
  {/each}
{/snippet}
{#snippet chopAromatics()}
  {@const time=part(p,.035,.94)*chopXs.length}
  {@const pass=Math.min(chopXs.length-1,Math.floor(time))}
  {@const f=time-pass}
  {@const completed=pass+Number(f>=.52)}
  {@const press=ease(f,.04,.52)-ease(f,.59,.88)}
  {@render board()}
  {#each onionXs as x,n (x)}
    {@const cuts=Math.max(0,Math.min(2,completed-n*2))}
    <g transform="translate({x} 117)">
      {#if cuts<2}
        <clipPath id="{id}-onion-{n}"><rect x={cuts ? -8 : -26} y="-27" width="54" height="55" /></clipPath>
        <g clip-path="url(#{id}-onion-{n})"><g transform="scale(.57) translate(-148 -112)">{@render peeledOnion()}</g></g>
      {/if}
      {#each [-16,0,15] as col,c (col)}
        {#if cuts>(c===0 ? 0 : 1)}
          {@const split=ease(time,n*2+(c===0 ? .52 : 1.52),n*2+(c===0 ? .92 : 1.92))}
          {#each [0,1,2,3,4,5] as k (k)}
            <g transform="translate({col+(k%2-.5)*8+(c-1)*split*2.7} {Math.floor(k/2)*8+6+(k%2?2:-2)*split}) rotate({(k*23-41)*split}) scale(.81)">
              {@render onionDie()}
            </g>
          {/each}
        {/if}
      {/each}
    </g>
  {/each}
  {#each cloveXs as x,n (x)}
    {@const start=6+n*3}
    {@const cuts=Math.max(0,Math.min(3,completed-start))}
    <g transform="translate({x} 0)">
      {#if cuts<3}
        <clipPath id="{id}-cloves-{n}"><rect x={cuts===0 ? -12 : chopXs[start+cuts-1]-x} y="96" width="28" height="48" /></clipPath>
        <g clip-path="url(#{id}-cloves-{n})">
          {#each [115,133] as y (y)}
            <path transform="translate(0 {y})" d="M-9 0 C-11 -7 -3 -12 3 -13 Q8 -15 8 -17 Q13 -3 4 2 Q-4 5 -9 0Z" fill="#fff1d2" stroke="#a18665" stroke-width="1.6" />
          {/each}
        </g>
      {/if}
      {#each [-7,-1,6] as col,c (col)}
        {#if c<cuts}
          {@const spread=ease(time,start+c+.52,start+c+.88)}
          {#each [0,1,2,3,4,5,6,7] as k (k)}
            <path transform="translate({col+(k%2-.5)*(3+2*spread)} {110+Math.floor(k/2)*6+(k%2)*2+spread*3}) rotate({(k*31+c*13)*spread})" d="M-1.9 -1.6 l3.6 -.4 .9 2.6 -2.7 1.2 -1.7 -1Z" fill="#fff0c9" stroke="#ad9374" stroke-width=".75" />
          {/each}
        {/if}
      {/each}
    </g>
  {/each}
  <ChefKnife transform="translate({mix(chopXs[pass],chopXs[Math.min(pass+1,chopXs.length-1)],ease(f,.83,1))} {139-28*(1-press)}) rotate(-105) scale(.67) translate(48 22)" />
{/snippet}
{#snippet baconCuts()}
  {@render board()}
  <g transform="translate(160 115) scale(2.42 2.12)">
    {#if contact<4}
      <clipPath id="{id}-whole"><rect x={edges[contact]} y="-12" width="68" height="24" /></clipPath>
      <g clip-path="url(#{id}-whole)">{@render bacon(0)}</g>
    {/if}
    {#each edges.slice(0,-1) as left,k (left)}
      {#if k<contact || contact===4}
        {@const out=shift(Math.min(k,3))}
        <clipPath id="{id}-piece-{k}"><rect x={left} y="-12" width={edges[k+1]-left} height="24" /></clipPath>
        <g transform="translate({(-10+k*3.35)*out} {(k%2?2:4.7)*out})"><g clip-path="url(#{id}-piece-{k})">{@render bacon(0)}</g></g>
      {/if}
    {/each}
  </g>
  <ChefKnife transform="translate({160+2.42*mix(edges[i+1],edges[Math.min(4,i+2)],next)} {125-28*(1-down)}) rotate(-105) scale(.65) translate(48 22)" />
{/snippet}
{#snippet shoulderSection(left: number, back: number, w: number, depth: number)}
  <!-- Retain the original muscle and marbling in every cut face; never scale the roast. -->
  <clipPath id="{id}-top-{left}-{back}"><rect x={left} y={back} width={w} height={depth} /></clipPath>
  <g clip-path="url(#{id}-top-{left}-{back})">
    <rect x="0" y="0" width="102" height="32" rx="5" fill="#d68f80" stroke="none" />
    <path d="M-2 5 Q15 1 32 8 T72 9 Q86 5 103 10 M4 22 Q19 13 33 19 T73 21 Q87 17 102 23" stroke="#e9b5a4" stroke-width="3.5" fill="none" />
    <path d="M10 1 Q18 6 22 6 m18 13 q14 5 21 5 m22 -16 12 -3" fill="none" stroke="#f4d0b9" stroke-width="2" />
  </g>
  <path d="M{left} {back}h{w}v{depth}h{-w}Z" fill="none" stroke="#965e52" stroke-width="1.25" />
  <path d="M{left} {back+depth}h{w}l5 17q-2 3 -5 3h{-w+4}Z" fill="#b7786b" stroke="#905949" stroke-width="1.55" />
  <path d="M{left+w} {back}l5 16v{depth+1}l-5 -17Z" fill="#a96a5e" stroke="#8c5749" stroke-width="1.3" />
  <path d="M{left+5} {back+depth+6} q{w*.21} -3 {w*.39} 0 t{w*.51} 0" stroke="#ddab96" fill="none" stroke-width="1.8" />
{/snippet}
{#snippet shoulderCuts()}
  {@render board()}
  <g transform="translate(105 91) skewX(-15)">
    {#if contact===0}
      {@render shoulderSection(0,0,102,32)}
    {:else}
      {#each [0,1] as row (row)}
        {@const cross=Math.min(2,Math.max(0,contact-1-2*row))}
        <g transform="translate(0 {(row===0 ? -12 : 13)*shift(0)})">
          {#each [0,1,2] as col (col)}
            {#if col<=cross}
              {@const slide1=shift(1+2*row)}
              {@const slide2=shift(2+2*row)}
              <g transform="translate({col===0 ? -9*slide1-7*slide2 : col===1 ? -5*slide2 : 3.8*slide2} 0)">
                {@render shoulderSection(col*34,16*row,col===cross ? 102-col*34 : 34,16)}
              </g>
            {/if}
          {/each}
        </g>
      {/each}
    {/if}
  </g>
  {@const pose=knifeSites[i]}
  {@const after=knifeSites[Math.min(4,i+1)]}
  {@const cross=i===0 ? next : 1}
  <ChefKnife transform="translate({mix(pose[0],after[0],next)} {mix(pose[1],after[1],next)-20*(1-down)}) rotate({mix(pose[2],after[2],next)}) scale({mix(1.34,.53,ease(cross,0,.45))}) translate(48 22)" />
{/snippet}

{#if step===1}{@render soaking()}
{:else if step===2}{@render draining()}
{:else if step===3}{@render chopAromatics()}
{:else if step===4}{@render baconCuts()}
{:else if step===5}{@render shoulderCuts()}{/if}
