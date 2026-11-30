<svelte:options namespace="svg" />
<script lang="ts">
  import { broth, pan, contents, beans, bean, meat, herbs, orange, clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { lid } from './OssobucoFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { riceBed } from './CabbageRollFood.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import KitchenLadle from './KitchenLadle.svelte';

  let { step, progress:p }: { step:number; progress:number } = $props();
  const specks=beans.slice(0,14);
  const platedBeans=beans.slice(12);
  const sides=[[-21,-4,'rib'],[18,-5,'shoulder'],[-3,5,'chorizo']] as const;
</script>

{#snippet slow()}
  {@const closed=ease(p,.025,.22)-ease(p,.72,.86)}
  {@const done=ease(p,.29,.72)}
  <path d="M82 150 q-3 15 11 15 h10 v-12 m109 -4 q6 16 -9 16 h-8 v-13" fill="#56524c" />
  <path d="M71 105 Q52 99 53 111 Q52 122 73 123 M236 104 Q255 100 254 110 Q256 122 235 123" fill="none" stroke="#49494a" stroke-width="8" />
  <path d="M67 89 Q68 138 77 149 Q89 164 151 166 Q219 167 231 148 Q239 125 240 89Z" fill="#829ea2" stroke="#4d6164" />
  <path d="M75 112 q2 23 10 31 m4 5 7 3" fill="none" stroke="#bed0c9" stroke-width="3.5" />
  <ellipse cx="154" cy="91" rx="88" ry="25" fill="#514744" stroke="#434344" stroke-width="2.6" />
  <ellipse cx="154" cy="91" rx="79" ry="20" fill="#765b4b" stroke="#b6a48b" stroke-width="2.2" />
  <g transform="translate(154 92) scale(.93 .90)">{@render contents(1,done)}</g>
  <g transform="translate(154 91) scale(.89 .78) translate(-146 -120)">{@render cover(1-closed,done)}</g>
  <rect x="99" y="122" width="109" height="34" rx="9" fill="#657a7c" stroke="#52676b" />
  <rect x="106" y="128" width="52" height="22" rx="3" fill="#364b4b" stroke="#506366" />
  <text x="132" y="144" text-anchor="middle" stroke="none" fill="#e6e9c2" font-family="monospace" font-weight="bold" font-size="15">{done<.01?'4:00':done<.99?`${Math.floor(4*(1-done))}:${String(Math.floor(240*(1-done))%60).padStart(2,'0')}`:'0:00'}</text>
  <circle cx="182" cy="131" r="6" fill="#d2d3c4" stroke="#425457" /><path d="M182 131v-4" transform="rotate({-70+120*ease(p,.21,.29)} 182 131)" stroke="#425457" />
  <text x="182" y="151" text-anchor="middle" fill="#fbf8dc" stroke="none" font-size="10.5" font-weight="700" font-family="system-ui,sans-serif">SHORT</text>
  {#if p>.76}<g opacity={ease(p,.76,.87)}>{@render steam(141,74,p)}</g>{/if}
  {#if p>.81}
    {@const probe=ease(p,.82,.92)}
    <g transform="translate({203-17*probe} {49+41*probe}) scale(.72)" opacity={probe}>{@render fork()}</g>
  {/if}
{/snippet}

{#snippet scoop(t:number,x1:number,y1:number,x2:number,y2:number,index:number)}
  <!-- Start with the empty bowl *in* the source; turn its lip over the receiving dish. -->
  {@const loaded=ease(t,.06,.19)-ease(t,.69,.88)}
  {@const go=ease(t,.19,.64)}
  {@const exit=ease(t,.90,1)}
  {@const tip=51*(ease(t,.57,.72)-ease(t,.88,.98))}
  {@const x=mix(x1,x2-5,go)+20*exit}
  {@const y=mix(y1,y2-27,go)-18*Math.sin(Math.PI*go)-39*exit}
  {@const flow=ease(t,.68,.74)-ease(t,.85,.90)}
  {#if t>0 && t<1}
    <g transform="translate({x} {y}) rotate({tip}) scale(.88) translate(11 1)" opacity={1-exit}>
      <KitchenLadle full={loaded} liquid={broth} />
      {#if loaded>.02}<g transform="translate(-12 -2) scale(.66)" opacity={loaded}>{@render bean(index)}<g transform="translate(9 -1) scale(.49)">{@render meat(index%2?'chorizo':'shoulder',1)}</g></g>{/if}
    </g>
    {#if flow>0}<path d="M{x+7} {y+5} q4 10 {x2-x-7} {y2-y-5}" fill="none" stroke={broth} stroke-width={5.5*flow} />{/if}
  {/if}
{/snippet}
{#snippet pressure()}
  {@const time=part(p,.01,.98)*2}
  {@const batch=Math.min(1,Math.floor(time))}
  {@const t=time-batch}
  {@const load=ease(t,.105,.15)}
  {@const unload=ease(t,.935,.97)}
  {@const closed=ease(t,.19,.32)-ease(t,.74,.85)}
  {@const locked=ease(t,.32,.38)-ease(t,.69,.74)}
  {@const pin=ease(t,.38,.46)-ease(t,.61,.685)}
  {@const cooked=ease(t,.46,.61)}
  {@const remaining=1-(load+batch)/2}
  {@const inCooker=load-unload}
  {@const served=(batch+unload)/2}
  {@const level=146-17*inCooker}
  <!-- The locking bar stays engaged until the pressure indicator falls. -->
  <g transform="translate(53 101) scale(.42)">{@render pan(0,0,'#846c60')}
    {#if remaining>0}<g transform="translate(0 {3*(1-remaining)}) scale({.79+.18*remaining} {.66+.34*remaining})">{@render contents(1,0)}</g>{/if}
  </g>
  {@render burner(159,168,.86*(ease(t,.38,.42)-ease(t,.59,.61)))}
  <path d="M97 105 Q75 101 75 110 Q75 118 98 118 M222 104 L268 97 Q276 95 277 103 Q277 110 268 110 L222 117Z" fill="#4e5150" stroke="#363e3f" />
  <path d="M94 93 L99 139 Q102 156 125 160 Q165 171 204 155 Q219 150 220 140 L224 93Z" fill="#b2bdba" stroke="#596369" />
  <path d="M104 116 q1 25 7 29 m6 6 9 2 M209 126l-3 16" fill="none" stroke="#edf0e3" stroke-width="3.2" />
  <ellipse cx="159" cy="94" rx="66" ry="20" fill="#d5ded7" stroke="#606e6e" />
  <ellipse cx="159" cy="94" rx="61" ry="16.7" fill="#767b73" stroke="#526466" stroke-width="1.3" />
  <!-- Cut away the near wall while loading so the space above the beans is visible. -->
  {#if closed<1}
    <g opacity={1-closed}>
      <path d="M99 94 Q99 78 159 78 Q219 78 219 94 L212 139 Q209 153 159 154 Q111 154 106 139Z" fill="#8b9691" stroke="#64736f" stroke-width="1.4" />
      <ellipse cx="159" cy="144" rx="49" ry="9" fill="#77837e" stroke="#6b7974" stroke-width="1" />
      {#if inCooker>0}
        <path d="M108 {level} Q159 {level-17} 210 {level} L208 143 Q203 154 159 154 Q112 154 110 145Z" fill="#60443d" stroke="none" opacity={ease(inCooker,0,.22)} />
        <g transform="translate(159 {level}) scale({.63*Math.sqrt(inCooker)} {.55*Math.sqrt(inCooker)})">{@render contents(1,cooked)}</g>
      {/if}
      <path d="M100 96 L106 139 M218 96 L212 139" fill="none" stroke="#dae2d9" stroke-width="2" stroke-dasharray="4 3" />
    </g>
  {/if}
  {#if closed>0}<g transform="translate({159+4*(1-closed)} {94-47*(1-closed)}) rotate({7*(1-closed)})" opacity={ease(closed,0,.22)}>
    <path d="M-67 0 Q-60 -15 -45 -18 Q-28 -27 4 -24 Q52 -24 67 -2 Q69 10 30 16 Q-30 23 -65 6Z" fill="#c1cbc5" stroke="#576364" />
    <path d="M-62 0 Q-15 20 61 2 M-48 -10 q10 -6 21 -7" fill="none" stroke="#f4f3e5" stroke-width="2.5" />
    <path d="M-41 -11 L19 -17 L{58+8*locked} {-9+5*locked} L{113+5*locked} {-20+16*locked} q8 0 8 6 l-1 6 -51 7 -46 -11 -63 5Z" fill="#505957" stroke="#344244" />
    <path d="M-14 -19v-8h8v8Z" fill="#80918d" /><ellipse cx="-10" cy="-27" rx="8" ry="5" fill="#4c5652" />
    <path d="M22 -21v{-4-7*pin}h5v{4+7*pin}Z" fill="#c44d3b" stroke="#72463c" stroke-width="1.15" />
  </g>{/if}
  <g transform="translate(260 145) scale(.67 .65)">{@render bowl()}
    {#if served>0}<g transform="scale({.76*Math.sqrt(served)} {.65*Math.sqrt(served)})">{@render contents(1,1)}</g>{/if}
  </g>
  {@render clock(52,169,'30 min',cooked)}
  {@render scoop(part(t,0,.165),53,101,159,level,batch)}
  {@render scoop(part(t,.85,.986),159,129,260,145,batch+1)}
{/snippet}
{#snippet oven()}
  {@const coverPan=ease(p,.01,.135)-ease(p,.88,1)}
  {@const insert=ease(p,.15,.34)-ease(p,.74,.88)}
  {@const shut=ease(p,.35,.45)-ease(p,.65,.735)}
  {@const cooked=ease(p,.43,.68)}
  <KitchenOven heat={1} setting="160°C" fanSetting="140°C" door={1-shut}>
    <g transform="translate({mix(153,160,insert)} {mix(128,96,insert)}) scale({mix(.91,.42,insert)})">
      {@render pan(0,0,'#887064')}{@render contents(1,cooked)}
      {#if coverPan>0}<g transform="translate({62*(1-coverPan)} {-66*(1-coverPan)}) rotate({12*(1-coverPan)}) scale(.855 .92)" opacity={ease(coverPan,0,.22)}>{@render lid()}</g>{/if}
      {#if p>.9}{@render steam(0,-18,p)}{/if}
    </g>
  </KitchenOven>
  {#if p>.37 && p<.85}<g opacity={ease(p,.37,.45)-ease(p,.72,.85)}>{@render clock(251,170,'3–4 h',cooked)}</g>{/if}
{/snippet}
{#snippet serving()}
  {@const serving=part(p,.02,.56)*2}
  {@const n=Math.min(1,Math.floor(serving))}
  {@const f=serving-n}
  {@const portion=(n+ease(f,.685,.89))/2}
  {@const zoom=ease(p,.58,.77)}
  {@const potX=74-173*zoom}
  {@const plateX=212-49*zoom}
  {@const plateY=133-4*zoom}
  {@const size=1+.22*zoom}
  {@const fan=ease(p,.58,.735)}
  {@const herbTip=ease(p,.708,.77)-ease(p,.89,.95)}
  <g transform="translate({potX} 76) scale(.67)">{@render pan(0,0,'#846c60')}<g transform="scale({1-.10*portion} {1-.12*portion})">{@render contents(1,1)}</g>{@render steam(5,-16,p)}</g>
  <g transform="translate({plateX} {plateY}) scale({size})">
    <g transform="scale(1.13 1.80)">{@render plate()}</g>
    <!-- Tucked, irregular grain outlines give the rice mound a readable silhouette. -->
    <g transform="translate(-34 -6)">
      <path d="M-36 4 Q-39 -2 -32 -6 Q-31 -13 -24 -12 Q-20 -19 -13 -17 Q-6 -23 2 -19 Q8 -22 14 -16 Q23 -17 25 -11 Q34 -11 33 -4 Q42 0 36 7 Q24 18 -6 16 Q-30 16 -36 9Z" fill="#f2ead0" stroke="#c6b79c" stroke-width="1.25" />
      <g transform="translate(0 -1) scale(.62 .98)">{@render riceBed()}</g>
    </g>
    {#if portion>0}
      <g transform="translate(24 2) scale({Math.sqrt(portion)})">
        <path d="M-43 0 Q-48 -8 -34 -13 Q-20 -20 -10 -17 Q5 -22 16 -17 Q32 -17 34 -11 Q47 -8 48 0 Q51 8 40 11 Q34 19 14 17 Q0 23 -17 17 Q-36 19 -38 11 Q-47 8 -43 0Z" fill={broth} stroke="#4a2d2e" stroke-width="1.4" />
        {#each platedBeans as b (b.i)}<g transform="translate({40*b.x} {15*b.y}) rotate({b.angle}) scale(.60)">{@render bean(b.i)}</g>{/each}
        {#each sides as s (s)}<g transform="translate({s[0]} {s[1]}) rotate(-9) scale(.65)">{@render meat(s[2],1)}</g>{/each}
        <g transform="translate(14 9) rotate(-23) scale(.53)">{@render meat('chorizo',1)}</g>
      </g>
    {/if}
    {#each [0,1,2] as i (i)}
      <g transform="translate({mix(139+12*i,9+16*i,fan)} {mix(-62,-20-i*.7,fan)}) rotate({-24+10*i}) scale(.72)">{@render orange()}</g>
    {/each}
    {#if p>.58 && p<.795}<g transform="translate({mix(153,26,fan)+48*ease(p,.735,.795)} {mix(-62,-20,fan)-54*ease(p,.735,.795)}) scale(.74)" opacity={1-ease(p,.745,.795)}>{@render tongs(ease(p,.72,.75))}</g>{/if}
    {#if p>.68 && p<.95}<g transform="translate({16+30*(1-herbTip)} {-42-54*(1-herbTip)}) rotate({-26*herbTip}) scale(.61)">{@render spoon()}</g>{/if}
    {#each specks as s (s.i)}
      {@const drop=ease(p,.735+.006*s.i,.84+.006*s.i)}
      {#if drop>0}<g transform="translate({16+31*s.x*drop} {mix(-42,2+13*s.y,drop*drop)}) scale(.70)" opacity={ease(drop,0,.2)}>{@render herbs(s.i)}</g>{/if}
    {/each}
  </g>
  {#if p<.57}{@render scoop(f,74,74,plateX+24,plateY+2,n)}{/if}
  {@const spice=ease(p,.76,.95)}
  {#if spice>0}<g transform="translate({mix(349,257,spice)} {mix(72,88,spice)}) scale(.37 .44)">
    {@render bowl()}<ellipse rx="63" ry="13" fill="#be4932" stroke="#973c2c" stroke-width="1.8" /><path d="M-34 -2 q15 -5 26 -3 m23 8 12 -1" stroke="#f38b55" fill="none" stroke-width="2.6" /><g transform="translate(15 -2) rotate(10) scale(.53)">{@render spoon()}</g>
  </g>{/if}
  {#if portion>.7}<g opacity={portion*.87}>{@render steam(plateX-13,plateY-24,p)}</g>{/if}
{/snippet}

{#if step===14}{@render slow()}
{:else if step===15}{@render pressure()}
{:else if step===16}{@render oven()}
{:else if step===17}{@render serving()}{/if}
