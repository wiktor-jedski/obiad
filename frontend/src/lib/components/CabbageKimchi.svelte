<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './CabbageKimchiPrep.svelte';
  import { filling, napa, packedJar, vegetable } from './CabbageKimchiFood.svelte';
  import { board, bowl, ease, mix, part, sieve, spoon } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { timer } from './PadThai.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';

  let { step, progress: t }: { step: number; progress: number } = $props();
  const id = $props.id();
  const quarters = [0,1,2,3];
  const salt = Array.from({length: 32}, (_, i) => ({ dx: (i * 13 % 19) - 9, land: (i * 37 % 86) - 43, delay: i / 55 }));
  const cuts = Array.from({length: 32}, (_, i) => {
    const r = Math.sqrt((i+.5)/32), a = i * 2.4;
    return { x: 60*r*Math.cos(a), y: 13*r*Math.sin(a), a: i*37%100-50, kind: i%4 };
  });
  const brine = '#a4ccd0';
</script>

{#snippet waterBowl(level = 1)}
  {@render bowl()}
  <ellipse rx={63 * level} ry={13 * level} cy={4*(1-level)} fill={brine} stroke="#89b5b4" stroke-width="1" />
  <path d="M-48 1 q8 -5 19 -6 m48 12 q14 -1 23 -4" stroke="#d5ebe1" stroke-width="1.5" fill="none" opacity={level} />
{/snippet}

{#snippet basin()}
  <path d="M-74 -9 Q-74 -13 -67 -15 L-49 -26 H59 L76 -14 Q80 -12 78 -5 L72 29 Q70 36 61 36 H-57 Q-67 36 -69 27Z" fill="#b2cbbe" stroke="#57766f" />
  <path d="M-70 -11 L-48 -22 H56 L72 -12 L55 11 H-53Z" fill="#93b5a9" stroke="#789b90" stroke-width="1.4" />
{/snippet}
{#snippet basinFront(level = 0)}
  {#if level > 0}
    {@const y = 28-37*level}
    <path d="M{-65-6*level} {y} Q-40 {y-4} 0 {y} T{69+5*level} {y} L69 28 Q68 33 60 33 H-57 Q-65 33 -66 26Z" fill={brine} opacity=".61" stroke="#79a8a8" stroke-width="1.5" />
  {/if}
  <path d="M-72 -9 H76 L71 29 Q70 35 61 35 H-57 Q-66 35 -68 27Z" fill="#d6e5d7" fill-opacity=".2" stroke="#6e948b" />
  <path d="M-63 -1 l3 20 m119 7 3 -8" fill="none" stroke="#e8f1de" stroke-width="2.4" />
{/snippet}

{#snippet stir(x: number, y: number, phase: number)}
  {@const reach = ease(phase,0,.12) - ease(phase,.87,1)}
  {#if reach > 0}
    {@const a = Math.PI*5*phase}
    <g opacity={Math.min(1,reach*4)}><WoodenSpoon x={x+35*Math.sin(a)*reach+58*(1-reach)} y={y+7*Math.cos(a)*reach-53*(1-reach)} angle={22+16*Math.sin(a)} /></g>
  {/if}
{/snippet}

{#snippet rinse(soft: number)}
  {@const flow = ease(t,.015,.11) - ease(t,.49,.59)}
  {@const drain = ease(t,.53,.81)}
  {@const swing = Math.sin(t*Math.PI*4)*flow}
  <ellipse cx="154" cy="186" rx="107" ry="8" fill="#96b5b4" stroke="#6f9191" />
  <g transform="translate(153 {119-9*drain}) rotate({-8*drain})">
    <g transform="scale(1.21 .99)">{@render sieve()}</g>
    <g transform="translate(-53 -3)">
      {#each quarters as i (i)}
        <g transform="translate({i*4} {-11+i*3.1}) rotate({-16+i*7+1.5*swing}) scale(.79)"><use href={'#'+id+'-washed'} /></g>
      {/each}
    </g>
  </g>
  {@render shower(148 + 12*swing,28,69 + 7*Math.cos(t*7)*flow,flow)}
  {#each [-33,-16,0,20,36] as x, i (x)}
    {@const phase = (3.4*t+i*.21)%1}
    <path d="M{148+x+2*phase} {153+phase*24} q-3 6 .8 6 q3 -1 -.8 -6Z" fill={soft && t < .3 ? '#c1cba9' : '#9dd2dc'} stroke="none" opacity={(ease(t,.045,.16)-ease(t,.70,.97))*Math.sin(phase*Math.PI)} />
  {/each}
{/snippet}

<g stroke="#413c30" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step === 1 || step === 7 || (step >= 9 && step <= 11)}
    <Prep {step} progress={t} />
  {:else if step === 2 || step === 6}
    <defs><g id={id+'-washed'}>{@render napa(step===6?1:0,step===6?.23:.12)}</g></defs>
    {@render rinse(step===6?1:0)}
  {:else if step === 3}
    {@const pour = ease(t,.085,.48)}
    {@const leave = ease(t,.48,.62)}
    {@const turn = part(t,.49,.99)}
    <g transform="translate(155 122) scale(1.32 1.08)">{@render waterBowl()}</g>
    <g transform="translate({143-108*leave} {47-27*leave}) rotate({-53*pour}) scale(.45) translate(68 0)" opacity={1-leave}>
      {@render bowl()}
      <path d="M-61 0 Q-46 -11 -34 -10 Q-20 -19 -6 -15 Q14 -23 30 -12 Q47 -11 60 1 Q17 11 -23 9Z" fill="#f0efdc" stroke="#c4c6b5" transform="scale({1-pour} {1-pour})" />
    </g>
    {#each salt as s, i (s)}
      {@const drop = part(t,.10+s.delay*.46,.22+s.delay*.46)}
      {#if drop > 0}
        <path d="M-2 -2 l3.6 -.7 1 3.1 -3 1.3Z" transform="translate({143+s.dx+mix(0,s.land,drop)*drop} {mix(48,121+(i%5)-2,drop*drop)}) rotate({i*19+55*drop})" fill="#f7f6e5" stroke="#9cae9e" stroke-width=".65" opacity={1-ease(turn,.16,.79)} />
      {/if}
    {/each}
    {@render stir(158,122,turn)}
  {:else if step === 4}
    <defs><g id={id+'-dip'}>{@render napa()}</g></defs>
    <g transform="translate(50 142) scale(.61 .63)">{@render plate()}</g>
    <g transform="translate(146 133) scale(.69 .77)">{@render waterBowl()}</g>
    <g transform="translate(247 135) scale(.82 .9)">{@render basin()}</g>
    {#each quarters as i (i)}
      {@const u = part(part(t,.01,.98)*4-i)}
      {@const dip = ease(u,.06,.33)}
      {@const remove = ease(u,.43,.84)}
      {@const x = mix(17+i*2,113,dip) + (98+i)*remove}
      {@const y = mix(128+i*2,136,dip) - 45*Math.sin(dip*Math.PI) - 57*Math.sin(remove*Math.PI) + (i*3-11)*remove}
      <g transform="translate({x} {y}) rotate({-10+i*3+9*dip-10*remove}) scale(.54)"><use href={'#'+id+'-dip'} /></g>
      {#if u > 0 && u < 1}
        <g transform="translate({x+23} {y-4-20*(1-ease(u,0,.055)+ease(u,.86,.98))}) scale(.6)" opacity={ease(u,0,.025)-ease(u,.93,1)}>{@render tongs(1-ease(u,0,.055)+ease(u,.84,.93))}</g>
      {/if}
    {/each}
    <path d="M99 133 Q142 147 193 133 Q187 158 151 161 Q116 160 99 133Z" fill={brine} opacity=".65" stroke="#7aa6a5" stroke-width="1.2" />
    <g transform="translate(247 135) scale(.82 .9)">{@render basinFront()}</g>
  {:else if step === 5}
    {@const soak = ease(t,.45,.95)}
    {@const amount = ease(t,.12,.43)}
    {@const tip = ease(t,.02,.15)-ease(t,.43,.54)}
    {@const out = ease(t,.45,.59)}
    <defs><g id={id+'-soak'}>{@render napa(soak,.1)}</g></defs>
    <g transform="translate(157 127) scale(1.25 1.15)">{@render basin()}</g>
    {#each quarters as i (i)}
      <g transform="translate({82+i*3} {114+i*5+5*soak}) rotate({-12+i*4}) scale(1.03)"><use href={'#'+id+'-soak'} /></g>
    {/each}
    <g transform="translate(157 127) scale(1.25 1.15)">{@render basinFront(amount)}</g>
    {#if out < 1}<g transform="translate({180+115*out} {56-34*out}) rotate({-56*tip}) scale(.6) translate(68 0)" opacity={1-out}>{@render waterBowl(1-amount)}</g>{/if}
    {@const lead = part(t,.115,.2)}
    {@const tail = part(t,.395,.47)}
    {#if lead > tail}<path d="M180 56 Q170 72 169 118" pathLength="1" stroke-dasharray="{lead-tail} 2" stroke-dashoffset={-tail} fill="none" stroke={brine} stroke-width="5.4" />{/if}
    <g transform="translate(10 5)" opacity={ease(t,.39,.52)}>{@render timer('6–8 h',soak)}</g>
  {:else if step === 8}
    {@const mixIn = ease(t,.38,.87)}
    {@const turn = part(t,.32,.98)}
    <g transform="translate(156 123) scale(1.31 1.08)">
      {@render bowl()}{@render filling(0,turn*4)}
      <!-- Flakes, two pale seasoning piles and the two colours of mince remain separate until stirred. -->
      <g opacity={1-mixIn}>
        <path d="M-46 2 q4 -4 9 -5 q7 -6 15 0 l3 3 q-10 5 -27 2Z" fill="#f2f0de" stroke="#c6bfa6" stroke-width=".8" />
        <path d="M-17 5 q4 -5 11 -8 q8 0 15 6 q-9 5 -26 2Z" fill="#e3d3b1" stroke="#b6a48a" stroke-width=".8" />
        {#each salt as s, i (s)}<path d="M-2 -1 l3 -1.6 1.5 2.9 -3 1Z" transform="translate({(i%3?24:44)+s.dx*.91} {-1+i%7-3}) rotate({i*17})" fill={i%3?'#eee1b4':'#d6b17c'} stroke="#b69b6b" stroke-width=".6" />{/each}
      </g>
      <ellipse cx="13" cy="1" rx={28*ease(t,.07,.29)} ry={5*ease(t,.07,.29)} fill="#81462b" stroke="none" opacity={1-mixIn} />
    </g>
    {@render cupPour(part(t,0,.49),179,123,'#8e5131',.33,62)}
    {@render stir(156,123,turn)}
  {:else if step === 12}
    {@const toss = part(t,.55,.98)}
    {@const slide = ease(t,.05,.22)}
    {@const exit = ease(t,.47,.62)}
    <g transform="translate(174 128) scale(1.3 1.06)">{@render bowl()}{@render filling(0,3*toss)}</g>
    {#if exit < 1}<g transform="translate({78-136*exit} {64-7*exit}) rotate({18*slide}) scale(.4) translate(-159 -119)">{@render board()}</g>{/if}
    {#each cuts as c,i (c)}
      {@const u = ease(t,.075+i%11*.018,.315+i%11*.018)}
      {@const ang = toss * Math.PI*1.6}
      {@const destX = 174+c.x*Math.cos(ang)-3.4*c.y*Math.sin(ang)}
      {@const destY = 127+c.y*Math.cos(ang)+.23*c.x*Math.sin(ang)}
      <g transform="translate({mix(78+c.x*.62,destX,u)} {mix(61+c.y*.78,destY,u*u)-8*Math.sin(u*Math.PI)}) rotate({c.a + 31*u+36*toss}) scale(.76)">{@render vegetable(c.kind,toss)}</g>
    {/each}
    {@render stir(174,127,toss)}
  {:else if step === 13}
    {@const time = part(t,.09,.92)*5}
    {@const layer = Math.min(4,Math.floor(time))}
    {@const f = time-layer}
    {@const spread = ease(t,0,.1)}
    {@const loaded = ease(f,.02,.14)-ease(f,.51,.73)}
    {@const across = ease(f,.16,.47)-ease(f,.77,1)}
    {@const swipe = ease(f,.47,.72)*(1-ease(f,.77,1))}
    {@const dx = mix(248,182,across)-57*swipe}
    {@const dy = mix(101,99+layer*11,across)-38*Math.sin(across*Math.PI)+swipe*(2.5-layer)*5}
    <g transform="translate(167 138) scale(.9 .9) translate(-159 -119)">{@render board()}</g>
    <g transform="translate(247 103) scale(.69 .69)">{@render bowl()}{@render filling(1)}</g>
    <g transform="translate(68 130) scale(1.12)">{@render napa(1,spread,(layer+ease(f,.47,.73))/5)}</g>
    {#if t < .96}<g transform="translate({dx} {dy-13*(1-spread)}) rotate(-8) scale(.76)" opacity={1-ease(t,.92,.96)}>
      {@render spoon()}
      <g opacity={loaded} transform="rotate(-18)"><ellipse rx="12" ry="5" fill="#b84b29" stroke="#913b24" stroke-width="1" /><g transform="scale(.57)">{@render vegetable(layer%4,1)}</g></g>
    </g>{/if}
  {:else if step === 14}
    {@const fold = ease(t,.14,.53)}
    {@const wrap = part(t,.48,.95)}
    {@render board()}
    <g transform="translate({84+27*fold} 134) scale(1.24)">{@render napa(1,1-ease(t,.02,.27),1,fold,wrap)}</g>
  {:else if step >= 15 && step <= 17}
    <defs><g id={id+'-bundle'}>{@render napa(1,0,1,1,1)}</g></defs>
    {#if step === 15}
      {@const time = part(t,.01,.77)*4}
      {@const n = Math.min(3,Math.floor(time))}
      {@const f = time-n}
      {@const slide = ease(f,.06,.48)}
      {@const released = ease(f,.48,.85)}
      {@const descend = ease(released)}
      {@const lid = t < .78 ? -1 : ease(t,.78,.97)}
      {@const jarX = 208}
      {@const jarY = 140}
      {@const srcX = 32+n%2*34}
      {@const srcY = n<2 ? 119 : 145}
      {@const slotX = jarX + (n%2 ? 10 : -44)}
      {@const slotY = jarY + (n<2 ? 19 : -8)}
      {@const x = mix(srcX,slotX+12,slide) - 12*descend}
      {@const y = mix(srcY,slotY-96,slide)-33*Math.sin(slide*Math.PI)+96*descend}
      <g transform="translate(64 144) scale(.75 .83)">{@render plate()}</g>
      {#each quarters as i (i)}
        {#if i > n}<g transform="translate({32+i%2*34} {i<2?119:145}) scale(.69)"><use href={'#'+id+'-bundle'} /></g>{/if}
      {/each}
      <g transform="translate({jarX} {jarY})">{@render packedJar(id+'-bundle',n+released,lid)}</g>
      {#if f <= .48}<g transform="translate({x} {y}) rotate({(n%2?-5:6)*slide}) scale(.69)"><use href={'#'+id+'-bundle'} /></g>{/if}
      {#if t < .78}<g transform="translate({x+18} {y-12-19*(1-ease(f,0,.06)+ease(f,.84,1))}) scale(.57)" opacity={1-ease(f,.9,1)}>{@render tongs(1-ease(f,0,.06)+ease(f,.84,.96))}</g>{/if}
    {:else if step === 16}
      {@const night = ease(t,.09,.45)-ease(t,.68,.99)}
      <rect x="37" y="21" width="124" height="88" rx="3" fill="#ab8364" />
      <clipPath id={id+'-sky'}><rect x="43" y="27" width="112" height="75" /></clipPath>
      <g clip-path={'url(#'+id+'-sky)'}>
        <rect x="43" y="27" width="112" height="75" fill="#ecc48f" /><rect x="43" y="27" width="112" height="75" fill="#425573" opacity={night} />
        <circle cx={69+16*t} cy={57+70*ease(t,.05,.4)-70*ease(t,.71,.99)} r="11" fill="#f9df97" stroke="none" />
        <g transform="translate({95+39*t} {120-71*night})"><path d="M4 -10 A10 10 0 1 0 9 6 Q-2 7 -2 -1 Q-2 -7 4 -10Z" fill="#f2e7c1" stroke="none" /></g>
        <path d="M35 88 q22 -19 44 -7 q27 -24 52 -7 l31 -3 v36 H35Z" fill="#759783" /><path d="M35 91 q20 -11 43 -2 q36 -16 83 -7 v28 H35Z" fill="#567d6d" />
      </g>
      <path d="M98 26 v77 M43 66 h113" stroke="#9b7c63" stroke-width="3.5" /><path d="M31 105 H166 v6 H31Z" fill="#c39e79" />
      <path d="M24 153 H289 l12 15 H15Z" fill="#c7a582" /><path d="M15 168 H301 v8 H15Z" fill="#a17b5c" />
      <g transform="translate(192 123) scale(1.12)">{@render packedJar(id+'-bundle',4,1)}</g>
    {:else}
      {@const enter = ease(t,.04,.48)}
      {@const days = ease(t,.49,.96)}
      {@const zoom = .49*days}
      <g transform="translate({-103*zoom} {-85*zoom}) scale({1+zoom})">
        {@render fridge()}
        <g transform="translate({mix(67,216,enter)} {mix(132,122,enter)-18*Math.sin(enter*Math.PI)}) scale({mix(.86,.44,enter)})">{@render packedJar(id+'-bundle',4,1,days)}</g>
      </g>
      <g transform="translate(13 17)" opacity={enter}>{@render timer('2–3 d',days)}</g>
    {/if}
  {/if}
</g>
