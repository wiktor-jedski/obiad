<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import PierogiFilling from './PierogiFilling.svelte';
  import { masher } from './PorkChopsInMustardCreamSauceTools.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { potato, steam, bubbles, mash } from './PierogiFood.svelte';
  import { board, bowl, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { cabbageMash, ribbon, seasoning, shreds } from './PorkChopsInMustardCreamSauceFood.svelte';

  let {step, progress: t}: {step: number; progress: number} = $props();
  const id=$props.id();
  const tubers=[[67,101],[108,126],[61,147]];
  const drained=[[-26,-2],[20,-2],[-2,5]];
  const mashSites=[[-37,0],[32,1],[-1,-5]];
  const lanes=[-24,0,24];
  const milk='#f4ecda';
</script>

{#snippet peelRinse()}
  {@const time=part(t,.015,.71)*3}
  {@const n=Math.min(2,Math.floor(time))}
  {@const f=time-n}
  {@const strokes=part(f,0,.60)*3}
  {@const lane=Math.min(2,Math.floor(strokes))}
  {@const pass=strokes-lane}
  {@const sweep=ease(pass,.04,.68)}
  {@const reset=ease(pass,.72,1)}
  {@const rinse=ease(t,.71,.76)-ease(t,.93,.99)}
  {@const swing=15*Math.sin(2*Math.PI*part(t,.73,.96))*rinse}
  <g transform="translate(81 125) scale(.5 .74) translate(-160 -125)">{@render board()}</g>
  <ellipse cx="221" cy="178" rx="68" ry="10" fill="#8eaaab" stroke="#678d91" />
  <g transform="translate({220+swing} 128) scale(.79)">{@render sieve()}</g>
  {#each tubers as c,i (c)}
    {@const local=part(time-i,0,.60)*3}
    {@const carry=ease(time-i,.69,.97)}
    {@const x=mix(c[0],220+drained[i][0]+swing,carry)}
    {@const y=mix(c[1],125+drained[i][1],carry)-23*Math.sin(Math.PI*carry)}
    <g transform="translate({x} {y}) scale(.57)">
      {@render potato()}
      {#if local<3}
        <mask id={id+'-skin'+i}><rect x="-38" y="-26" width="77" height="54" fill="white" stroke="none" />
          {#each lanes as dx,k (dx)}<rect x={dx-12.1} y="-27" width="24.3" height={54*ease(local-k,.04,.68)} fill="black" stroke="none" />{/each}
        </mask>
        <g mask={'url(#'+id+'-skin'+i+')'}>{@render potato(true)}</g>
      {/if}
    </g>
    {#each lanes as dx,k (dx)}
      {@const strip=ease(local-k,.04,.68)}
      {@const discard=ease(local-k,.68,.99)}
      {#if strip>0}<g transform="translate({c[0]+.57*dx+5*discard} {c[1]+mix(-14+28*strip,19+(k%2)*3,discard)}) rotate({-21*discard})">
        <path d="M0 0 q-2 -6 -5 -5 t-4 -5" stroke="#aa7c52" stroke-width="2.7" fill="none" pathLength="1" stroke-dasharray="{strip} 2" />
      </g>{/if}
    {/each}
    {#if time-i>.60 && time-i<1}
      {@const grip=ease(time-i,.60,.69)-ease(time-i,.96,1)}
      <g transform="translate({x+3} {y-23*(1-grip)}) scale(.52)" opacity={Math.min(1,grip*4)}>{@render tongs(1-grip)}</g>
    {/if}
  {/each}
  {#if f<.67 && t<.71}
    <g transform="translate({tubers[n][0]+.57*mix(lanes[lane],lanes[Math.min(2,lane+1)],reset)} {tubers[n][1]+.57*mix(-26+53*sweep,-26,reset)-10*Math.sin(reset*Math.PI)}) scale(.85)" opacity={1-ease(f,.60,.67)}>{@render peeler()}</g>
  {/if}
  {@render shower(223,47,63,rinse)}
  {#each [-19,0,19] as dx (dx)}
    {@const phase=(t*8+dx*.13+4)%1}
    <path d="M{220+swing+dx} {157+16*phase} q-3 5 .4 6 q3 -1 -.4 -6Z" fill="#a4d5dc" stroke="none" opacity={rinse*Math.sin(phase*Math.PI)} />
  {/each}
{/snippet}

{#snippet boil()}
  {@const hot=ease(t,.23,.70)}
  {@const lower=ease(t,.64,.78)}
  {@const lift=ease(t,.8,.90)-ease(t,.91,.99)}
  {@render burner(160,172,.55+.45*hot)}<SoupVessel fill="#a7cdd0" />
  {#each drained as d,i (d)}
    <g transform="translate({160+d[0]*1.35} {111+d[1]+hot*1.1*Math.sin(t*21+i)-(i===1?10*lift:0)}) scale(.50 .43)">{@render potato()}</g>
  {/each}
  <path d="M100 112 Q117 119 134 117 Q157 120 175 117 Q199 119 220 112 Q216 126 163 127 Q109 126 100 112Z" fill="#a3cbd0" fill-opacity=".62" stroke="none" />
  <g opacity={1-ease(t,.33,.55)}>{@render seasoning(part(t,0,.38),'salt',146,111,41)}</g>
  {@render bubbles(t,hot)}<g transform="translate(157 94)">{@render steam(t,hot)}</g>
  {#if t>.59}<g transform="translate(187 {59+51*lower-10*lift}) scale(.82)" opacity={ease(t,.59,.65)}>{@render fork()}</g>{/if}
{/snippet}

<!-- The milk pan is the shared deep pot body with the skillet's long grip. The lip is at (65,0). -->
{#snippet milkPan(fill: number, heat: number)}
  <clipPath id={id+'-body'}><ellipse cx="160" cy="112" rx="66.3" ry="20.3" /><path d="M94 112 L98 147 Q99 166 160 166 Q220 166 222 147 L226 112Z" /></clipPath>
  <clipPath id={id+'-grip'}><path d="M238 112 L248 86 L310 63 L315 94 L246 124Z" /></clipPath>
  <g transform="translate(-160 -112)">
    <g transform="translate(-23 0)" clip-path={'url(#'+id+'-grip)'}><Skillet metalHandle /></g>
    <g clip-path={'url(#'+id+'-body)'}><SoupVessel fill="#857d70" /></g>
    {#if fill>0}
      <ellipse cx="160" cy={112+3*(1-fill)} rx={60*Math.sqrt(fill)} ry={15*Math.sqrt(fill)} fill={milk} stroke="#d7cebb" stroke-width="1" />
      {#each [-46,-37,-20,-7,11,26,39,48] as dx,i (dx)}
        {@const f=(t*5+i*.38)%1}
        <ellipse cx={160+dx} cy={109+((i*7)%10)-2*f} rx={1.6+3*f} ry={1+.85*f} fill="#fffaf0" stroke="#d1c6b1" stroke-width=".9" opacity={heat*(.5+.5*Math.sin(Math.PI*f))*fill} />
      {/each}
      <path d="M108 112 q5 -6 15 -7 m60 15 q19 -2 27 -8" fill="none" stroke="#fffdf3" stroke-width="2.8" opacity={heat*fill} />
    {/if}
  </g>
{/snippet}
{#snippet heatMilk()}
  {@const pour=part(t,0,.52)}
  {@const fill=ease(pour,.24,.70)}
  {@const heat=ease(t,.43,.93)}
  {@render burner(150,177,.55+.45*heat)}
  <g transform="translate(150 115) scale(1.09)">{@render milkPan(fill,heat)}</g>
  {#if pour<1}{@render cupPour(pour,151,115,milk,.8,64)}{/if}
  <g transform="translate(154 94)">{@render steam(t,heat)}</g>
{/snippet}

{#snippet milkAndMash()}
  {@const tilt=ease(t,.02,.15)-ease(t,.29,.43)}
  {@const milkIn=ease(t,.15,.33)}
  {@const out=ease(t,.32,.49)}
  {@const time=part(t,.39,.93)*3}
  {@const n=Math.min(2,Math.floor(time))}
  {@const f=time-n}
  {@const down=ease(f,.09,.43)-ease(f,.55,.83)}
  {@const next=ease(f,.78,1)}
  {@const smooth=ease(t,.77,.94)}
  <g transform="translate(160 131) scale(1.18 .98)">{@render bowl()}</g>
  <ellipse cx="160" cy="131" rx={67*milkIn} ry={13*milkIn} fill={milk} opacity={1-smooth} stroke="none" />
  {#each mashSites as d,i (d)}
    {@const crushed=ease(time-i,.37,.55)}
    <g transform="translate({160+d[0]} {130+d[1]})">
      {#if crushed<1}<g transform="scale({.55+.18*crushed} {.58-.32*crushed})" opacity={1-crushed}>{@render potato()}</g>{/if}
      <g transform="scale(.72 .69)" opacity={crushed*(1-smooth)}>{@render mash()}</g>
    </g>
  {/each}
  <g transform="translate(160 129) scale(1.94 1.15)" opacity={smooth}>{@render cabbageMash(0)}</g>
  {#if out<1}
    <g transform="translate({122-8*out} {85-13*out}) rotate({30*tilt}) scale(-.61 .61) translate(65 0)" opacity={1-out}>{@render milkPan(1-milkIn,1)}</g>
  {/if}
  {#if t>.11 && t<.36}
    {@const front=part(t,.11,.17)}
    {@const tail=part(t,.29,.36)}
    <path d="M122 85 Q127 94 129 130" fill="none" stroke={milk} stroke-width="5.6" pathLength="1" stroke-dasharray="{front-tail} 2" stroke-dashoffset={-tail} />
  {/if}
  {#if t>.34}
    <g transform="translate({160+mix(mashSites[n][0],mashSites[Math.min(2,n+1)][0],next)+27*ease(t,.92,1)} {89+36*down-29*ease(t,.92,1)}) scale(.96)" opacity={ease(t,.34,.41)-ease(t,.92,.99)}>{@render masher()}</g>
  {/if}
  <g transform="translate(167 104)">{@render steam(t,.55)}</g>
{/snippet}

{#snippet fold()}
  {@const tip=ease(t,.03,.20)}
  {@const out=ease(t,.37,.51)}
  {@const blend=ease(t,.37,.69)}
  {@const stir=part(t,.32,.71)}
  {@const reach=ease(stir,0,.12)-ease(stir,.85,1)}
  <g transform="translate(160 131) scale(1.18 .98)">{@render bowl()}</g>
  <g transform="translate(160 129) scale(1.94 1.15)">{@render cabbageMash(blend)}</g>
  {#if out<1}<g transform="translate({150-12*out} {84-8*out}) rotate({26*tip}) scale(.5 .45) translate(-248 -120)" opacity={1-out}><g transform="translate(146 120) scale(-1 1) translate(-146 -120)"><Skillet /></g></g>{/if}
  {#each shreds as s (s.i)}
    {@const at=.13+.0038*s.i}
    {@const slide=ease(t,at-.1,at)}
    {@const drop=part(t,at,at+.08)}
    {@const a=tip*26*Math.PI/180}
    {@const lx=.5*(-102+70*s.x)*(1-slide)}
    {@const ly=.45*17*s.y*(1-slide)}
    {#if blend<1}<g transform="translate({mix(150+lx*Math.cos(a)-ly*Math.sin(a),148+mix(28,53,blend)*s.x+10*blend,drop)} {mix(84+lx*Math.sin(a)+ly*Math.cos(a),123+s.y*mix(7,11,blend),drop*drop)}) rotate({s.angle+26*tip*(1-drop)}) scale({mix(.49,.73,drop)*(1-.68*blend)})" opacity={1-blend}>{@render ribbon(s.i,1)}</g>{/if}
  {/each}
  <g opacity={reach}><WoodenSpoon x={159+42*Math.sin(5*Math.PI*stir)*reach} y={128+8*Math.cos(5*Math.PI*stir)*reach-36*(1-reach)} angle={20+26*Math.sin(5*Math.PI*stir)} /></g>
  {#if t>=.68}{@render seasoning(part(t,.68,.85),'salt',137,129,28)}{/if}
  {#if t>=.82}{@render seasoning(part(t,.82,1),'nutmeg',179,129,32)}{/if}
{/snippet}

{#if step===12}{@render peelRinse()}
{:else if step===13}{@render boil()}
{:else if step===14}<PierogiFilling step={2} progress={t} />
{:else if step===21}{@render heatMilk()}
{:else if step===22}{@render milkAndMash()}
{:else if step===23}{@render fold()}{/if}
