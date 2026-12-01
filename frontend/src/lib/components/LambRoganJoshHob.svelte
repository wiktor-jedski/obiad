<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import Dairy from './ChickenHandiDairy.svelte';
  import { casserole, oil, crushed } from './BeefBourguignonFood.svelte';
  import { bubbles, cupPour } from './OssobucoFood.svelte';
  import { cover } from './BeefMandiFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { shreds } from './TandooriChickenFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { meat, wholeSpices, spice, pool, lamb, onionBits, onionBit } from './LambRoganJoshFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const aromaticSites=sites(22), paprikaSites=sites(17);
  const purees=[{kind:'madras',x:-.60,dest:-31},{kind:'paprika',x:.03,dest:2},{kind:'tomato',x:.62,dest:36}];
  // Lip and rim geometry is shared by the tipping dish and every piece that leaves it.
  const onionDish=[144,64,46] as const, aromaticDish=[169,67,48] as const;
  const pasteDish=[162,75,54] as const, spiceDish=[197,76,55] as const, meatDish=[163,76,53] as const;
  const oilAmount=$derived(step===8?ease(p,.10,.45):1);
  const gold=$derived(step===9?ease(p,.39,.9):Number(step>9));
  const season=$derived(step===11?ease(p,.59,.9):Number(step>11));
  const water=$derived(step===12?ease(p,.47,.69):Number(step>12));
  const dairy=$derived(step===13?ease(p,.64,.94):Number(step>13));
  const thick=$derived(step===14?ease(p,.30,.83):0);
  const low=$derived(step===13?ease(p,.04,.24):Number(step>13));
  const heat=$derived((step===8?ease(p,.07,.63):1)*(.99-.64*low));
  const simmer=$derived(step===14?ease(p,.22,.71):0);
  const closed=$derived(step===9?ease(p,.30,.42)-ease(p,.50,.60)+ease(p,.68,.76)-ease(p,.84,.945):step===14?ease(p,.04,.22)-ease(p,.78,.935):0);
  const stir=$derived(step===9?part(p,.55,.69)+part(p,.907,.995):step===10?part(p,.34,.94):step===11?part(p,.58,.96):step===12?part(p,.67,.95):step===13?part(p,.63,.94):0);
  const cycle=$derived(step===9?(p<.76?part(p,.55,.69):part(p,.907,.995)):stir);
  const angle=$derived(2*Math.PI*ease(cycle,.08,.92)*(step===9?1:2));
  const sn=$derived(Math.sin(angle)), cs=$derived(Math.cos(angle));
  const xy=(x:number,y:number)=>[160+x*cs-y*4.4*sn,93+y*cs+x/4.4*sn];
</script>

{#snippet dish(t:number,pose:readonly [number,number,number],deep=false)}
  {#if t<1}<g transform={tipPose(Math.min(t,.8),...pose,deep?71:67)} opacity={1-ease(t,.80,1)}>{#if deep}{@render bowl()}{:else}{@render plate()}{/if}</g>{/if}
{/snippet}
{#snippet onions()}
  {@const load=step===9?part(p,0,.33):1}
  {@const bed=step===9?ease(load,.48,.8):1}
  {#if step===9}{@render dish(load,onionDish,true)}{/if}
  {#if bed>0}<g transform="translate(160 93) scale({.94*bed} {.9*bed})" opacity={1-season*.85}><path d="M-89 2q2 -9 18 -13q15 -5 33 -5q22 -7 33 -4q24 -4 42 1q30 0 42 10q14 6 8 11q-5 10 -30 11q-23 7 -52 6q-32 4 -55 -2q-28 -1 -39 -15Z" fill={`hsl(${44-14*gold} ${59+15*gold}% ${79-35*gold}%)`} stroke="none"/></g>{/if}
  <g opacity={1-.58*season-.25*water}>
    {#each onionBits as s (s.i)}
      {@const pos=xy(82*s.x,17*s.y)}
      <g transform={load===1?`translate(${pos[0]} ${pos[1]})`:feedPose(load,...onionDish,s.x,s.y,s.i/114,pos[0],pos[1])}><g transform="rotate({s.angle+12*sn}) scale({.85+.22*load} {1-.23*gold})">{@render onionBit(s.i,gold,season)}</g></g>
    {/each}
  </g>
{/snippet}
{#snippet aromatics()}
  {@const load=step===10?part(p,0,.4):1}
  {@const blend=step===10?ease(p,.37,.83):1}
  {#if step===10}{@render dish(load,aromaticDish)}{/if}
  {#each aromaticSites as s (s.i)}
    {@const garlic=s.i%2===0}
    {@const pos=xy(mix((garlic?-23:19)+8*s.x,72*s.x,blend),mix(3*s.y,14*s.y,blend))}
    <g transform={load===1?`translate(${pos[0]} ${pos[1]})`:feedPose(load,...aromaticDish,(garlic?-.47:.42)+.30*s.x,.66*s.y,s.i/21,pos[0],pos[1])} opacity={1-.53*blend-.36*water}>
      <g transform="rotate({s.angle}) scale({garlic?.30-.15*blend:.94-.4*blend})">{#if garlic}{@render crushed()}{:else}{@render shreds()}{/if}</g>
    </g>
  {/each}
{/snippet}
{#snippet spices()}
  {@const pureesIn=step===11?part(p,.005,.35):1}
  {@const spicesIn=step===11?part(p,.30,.64):1}
  {#if step===11 && pureesIn<1}{@render dish(pureesIn,pasteDish)}{/if}
  {#if season<1}{#each purees as a,i (a)}
    {@const pos=xy(a.dest,2)}
    <g transform={feedPose(pureesIn,...pasteDish,a.x,0,(2-i)/2,pos[0],pos[1])} opacity={1-season}>
      <g transform="scale({1.05+season*.8} {1-.55*season})">{@render spice(a.kind)}</g>
    </g>
  {/each}{/if}
  {#if step===11 && p>.29 && spicesIn<1}<g opacity={ease(p,.29,.315)}>{@render dish(spicesIn,spiceDish)}</g>{/if}
  {#if step>11 || p>.29}<g opacity={step===11?ease(p,.29,.315):1}>
    {#each wholeSpices as s (s.i)}
      {@const pos=xy(s.x,s.y)}
      {@const x=s.i===0?-.44:s.i===1?.45:s.i===2?-.15:s.i<=8?-.83+.28*(s.i-3):-.55+.32*(s.i-9)}
      {@const y=s.i<3?(s.i===2?-.69:-.2):s.i<=8?.55:-.9}
      <g transform={spicesIn===1?`translate(${pos[0]} ${pos[1]})`:feedPose(spicesIn,...spiceDish,x,y,s.i/12,pos[0],pos[1])}><g transform="rotate({s.i%3*13+16*sn}) scale({1-.23*water-.09*thick})" opacity={1-.16*water-.06*thick}>{@render spice(s.kind)}</g></g>
    {/each}
  </g>{/if}
  {#if season>0 && step===11}{#each paprikaSites as s (s.i)}<ellipse cx={160+73*s.x*season} cy={95+13*s.y*season} rx="1.7" ry=".8" fill="#ce7142" stroke="none" opacity={season}/>{/each}{/if}
{/snippet}
{#snippet addLamb()}
  {@const load=step===12?part(p,0,.44):1}
  {#if step===12}{@render dish(load,meatDish)}{/if}
  {#each meat as m,i (m)}
    {@const pos=xy(m[0],m[1])}
    <g transform={load===1?`translate(${pos[0]} ${pos[1]})`:feedPose(load,...meatDish,(i%3-1)*.72,(i<3?-1:1)*.65,(5-i)/5,pos[0],pos[1])}>
      <g transform="translate(0 {-thick}) scale({.75+.25*load})">{@render lamb(i,.16*water+.12*dairy+.72*thick,.5*water+.15*thick,.32*water+.15*dairy+.53*thick)}</g>
    </g>
  {/each}
{/snippet}

{@render casserole(heat,'#795d42')}
{#if oilAmount>0}<g transform="translate(160 93)">{@render oil(oilAmount)}</g>{/if}
{#if step===8}
  <g transform="translate(159 93) scale(.72) translate(-159 -120)">{@render oilBottle(p*.47)}</g>
  <g transform="translate(160 93)" opacity={ease(p,.43,.89)} stroke="#fff0aa" stroke-width="1.65" fill="none"><path d="M-69 -1q{9+3*Math.sin(p*29)} -7 26 -6m57 17q19 1 32 -4m2 -15 12 3"/></g>
{/if}
{#if season>0}<g transform="translate(160 93)" opacity={season}>{@render pool(water,dairy,thick)}</g>{/if}
{#if step>=9}{@render onions()}{/if}
{#if step>=10}{@render aromatics()}{/if}
{#if step>=11}{@render spices()}{/if}
{#if step>=12}{@render addLamb()}{/if}
{#if step===12 && p>.38 && p<.76}
  {@const t=part(p,.39,.75)}
  <g opacity={ease(p,.38,.406)-ease(p,.71,.76)}>
    {@render cupPour(t,197,54,181,94,'#a8d1d2',.78,.74)}
    <text x="179" y="46" text-anchor="end" font-family="system-ui,sans-serif" font-size="13" font-weight="700" fill="#f3e8d2" stroke="none">300 ml</text>
  </g>
{/if}
{#if step===13}
  <g transform="translate(160 93) scale(.63) translate(-160 -119)"><Dairy step={13} progress={p}/></g>
  <g transform="translate(239 173)" opacity={1-ease(p,.31,.43)}><rect x="-18" y="-12" width="36" height="25" rx="8" fill="#6b6962"/><path d="m-10 3 -2 1m5 -8 -2 -2m8 -1v-3m6 5 2 -2" fill="none" stroke="#ebd9b7" stroke-width="1.3"/><circle r="8" fill="#a49e8c"/><path d="M0 1v-6" transform="rotate({49-115*low})" fill="none" stroke="#453f38" stroke-width="2.6"/></g>
{/if}
{#if step>=9}
  {@render bubbles(p,160,93,82,16,(step===9?ease(p,.18,.38):1)*(step===14?.34:step===13?.61-.32*low:.48))}
  {#if cycle>0 && cycle<1}
    {@const contact=ease(cycle,0,.08)-ease(cycle,.92,1)}
    <g opacity={contact}><WoodenSpoon x={160+46*sn+21*(1-contact)} y={93+10*cs-37*(1-contact)} angle={22+16*sn}/></g>
  {/if}
  {#if closed>0}{@render cover(closed,1)}{/if}
  <g transform="translate({closed>.7?78:133} {closed>.7?84:78})">{@render steam(p,step===9?.47*gold:step===14?.40+.33*simmer:.46)}</g>
{/if}
{#if step===10 || step===11 || step===14}
  {@const elapsed=part(p,step===10?.41:step===11?.61:.24,step===14?.82:.97)}
  {#if elapsed>0}
    <g transform="translate(23 24)" opacity={ease(elapsed,0,.10)}>
      <rect width={step===14?110:76} height="27" rx="8" fill="#f5e7cc" stroke="#817656" stroke-width="1.5"/>
      <circle cx="14" cy="13.5" r="8" fill="#fff7de" stroke="#847355" stroke-width="1.4"/>
      <path d="M14 13.5v-6" transform="rotate({295*elapsed} 14 13.5)" stroke="#655743"/>
      <text x="29" y="18.5" font-size="14" font-family="system-ui,sans-serif" font-weight="700" fill="#574b3e" stroke="none">{step===14?'40–60 min':step===10?'5 min':'30 s'}</text>
    </g>
  {/if}
{/if}