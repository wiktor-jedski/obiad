<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { plate } from './PierogiFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { bowl,spoon,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { first,roots,finish,broth } from './VenezuelanSancochoFood.svelte';
  import { meats,addition,seasoning,dish,helping } from './VenezuelanSancochoSoup.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const bowls=[[245,104,.70],[172,144,.84]];
</script>

{#snippet potful(x:number,y:number,s:number,served:number)}
  <g transform="translate({x} {y}) scale({s}) translate(-160 -112)">
    <SoupVessel fill="#827368"/>
    <clipPath id="{id}-pot-rim"><ellipse cx="160" cy="112" rx="60.5" ry="15.4"/></clipPath>
    <g clip-path="url(#{id}-pot-rim)"><g transform="translate(0 {served*3.2})">
      <ellipse cx="160" cy="112" rx="60.5" ry="15.4" fill={broth} stroke="none"/>
      {@render meats()}{@render addition(id,first)}{@render addition(id,roots)}{@render seasoning(1)}{@render addition(id,finish)}
    </g></g>
    {@render steam(153,89,p)}
  </g>
{/snippet}
{#snippet arepa(i:number)}
  <g transform="rotate({i?9:-12})"><path d="M-24 -2 Q-25 -9 -15 -13 Q-5 -18 8 -14 Q21 -14 25 -4 Q29 4 22 10 Q12 16 -1 16 Q-15 17 -23 10 Q-26 6 -24 -2Z" fill="#d5a663" stroke="#a37a4d" stroke-width="1.7"/>
    <path d="M-24 -4 Q-23 -13 -9 -15 Q2 -18 15 -13 Q25 -10 25 -2 Q24 7 11 11 Q-3 15 -15 10 Q-24 7 -24 -4Z" fill="#f1d491" stroke="#d7b577" stroke-width="1.1"/>
    <g fill="#c39050" stroke="none"><path d="M-15 -4q1 -5 5 -4l3 2 -3 1 -2 3Z M6 1q2 -4 5 -3l3 2 -3 3 -5 1Z"/><ellipse cx="7" cy="-7" rx="3" ry="1.3"/><ellipse cx="-6" cy="6" rx="2.3" ry="1.3"/></g><path d="m-18 2 2 1m16 -14 3 1m12 6 2 1" fill="none" stroke="#fff0c1" stroke-width="1.6"/>
  </g>
{/snippet}

{#if step===20}
  {@const set=ease(p,.005,.175)}
  {@const time=2*part(p,.17,.97)}
  {@const n=Math.min(1,Math.floor(time))}
  {@const t=time-n}
  {@const b=bowls[n]}
  {@const dip=ease(t,.014,.17)}
  {@const full=ease(t,.16,.225)}
  {@const lift=ease(t,.23,.39)}
  {@const carry=ease(t,.355,.61)}
  {@const empty=ease(t,.63,.79)}
  {@const fall=ease(t,.655,.816)}
  {@const back=ease(t,.83,1)}
  {@const tilt=50*(ease(t,.57,.72)-ease(t,.80,.90))}
  {@const rad=tilt*Math.PI/180}
  {@const x=mix(mix(73,b[0]-7,carry),73,back)}
  {@const y=mix(mix(74+(34+2.25*n)*dip-37*lift,b[1]-27,carry),74,back)}
  {@const lx=x+11*Math.cos(rad)}
  {@const ly=y+11*Math.sin(rad)}
  {@render potful(mix(160,73,set),mix(112,108,set),mix(1,.73,set),n+full)}
  {#each bowls as target,i (target)}
    {@const level=i<n?1:i===n?fall:0}
    <g transform="translate({target[0]+102*(1-set)} {target[1]}) scale({target[2]})" opacity={set}>
      {#if i<n}{@render dish(id,1,i)}
      {:else}{@render bowl()}{#if level>0}<ellipse rx={63*Math.sqrt(level)} ry={13.6*Math.sqrt(level)} cy={4*(1-level)} fill={broth} stroke="none"/>{/if}{/if}
    </g>
  {/each}
  {#if p>=.17}
    {@const flow=ease(t,.615,.674)-ease(t,.761,.807)}
    {#if flow>0}<path d="M{lx} {ly}Q{lx+4} {ly+8} {b[0]+1} {b[1]+3*(1-fall)}" fill="none" stroke={broth} stroke-width={5.5*flow}/>{/if}
    <g transform="translate({x} {y}) rotate({tilt}) scale(1.05) translate(11 1)" opacity={ease(p,.17,.19)*(n===1?1-back:1)}><KitchenLadle full={full*(1-empty)} liquid={broth}/></g>
    {#if full>0}<g transform="translate({mix(x,b[0],fall)} {mix(y-3,b[1],fall*fall)}) rotate({tilt*(1-fall)}) scale({mix(.30,b[2],fall)*full} {mix(.28,b[2],fall)*full})">{@render helping(id,1,n)}</g>{/if}
    {#if n===1 && fall>.93}<g opacity={ease(fall,.93,1)*.66}>{@render steam(b[0],b[1]-13,p)}</g>{/if}
  {/if}
{:else if step===21}
  {@const arrange=ease(p,.012,.34)}
  {@const bread=ease(p,.24,.63)}
  {@const lime=ease(p,.41,.76)}
  {@const sauce=ease(p,.6,.945)}
  {#if arrange<1}<g opacity={1-arrange}>{@render potful(73-100*arrange,108,.73,2)}</g>{/if}
  <g transform="translate({mix(245,207,arrange)} {mix(104,63,arrange)}) scale(.70)">{@render dish(id,1,0)}</g>
  <g transform="translate({mix(172,113,arrange)} {mix(144,128,arrange)}) scale({mix(.84,1.10,arrange)})">{@render dish(id,1,1)}</g>
  <g opacity=".77">{@render steam(mix(172,113,arrange),mix(130,113,arrange),p)}</g>
  <g transform="translate({240+120*(1-bread)} 152)" opacity={bread}>
    <g transform="scale(.86 .96)">{@render plate()}</g>
    <g transform="translate(-18 -4) rotate(-7)">{@render arepa(0)}</g><g transform="translate(17 0)">{@render arepa(1)}</g>
  </g>
  <g transform="translate({69-83*(1-lime)} {64-7*(1-lime)})" opacity={lime}>
    <g transform="translate(-5 10) scale(.47 .56)">{@render plate()}</g>
    <g transform="translate(6 -5) scale(.67)">{@render measuringCup(.69,'#d3d999')}</g>
    <g transform="translate(-20 6) rotate(-19) scale(.64)">{@render limeHalf()}</g>
  </g>
  <g transform="translate({270+74*(1-sauce)} {106-10*(1-sauce)})" opacity={sauce}>
    <g transform="scale(.35 .39)">{@render bowl()}<ellipse rx="63" ry="13.5" fill="#bf4732" stroke="#a64832" stroke-width="1.5"/>
      <path d="m-37 -2 4 1m12 -6 4 -1m18 7 4 1m12 -8 3 1m10 -1 3 1m-28 10 3 0" stroke="#f7bc70" stroke-width="3.4"/>
    </g><g transform="translate(7 -2) rotate(-9) scale(.42)">{@render spoon()}<ellipse rx="8" ry="3.2" fill="#bd4730" stroke="none"/></g>
  </g>
{/if}
