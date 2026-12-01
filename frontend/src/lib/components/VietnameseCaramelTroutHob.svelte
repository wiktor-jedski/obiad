<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { cover, thermometer, steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { pour } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { spoonPour } from './BelgianMeatballsInLiegeSyrupSauceFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { lemonSqueeze } from './TarbesSaladFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { defs, syrup, slice, food, garnish, pieces, toppings, cookedSlices } from './VietnameseCaramelTroutFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const crystals=sites(43), boils=sites(22), dishSites=sites(cookedSlices.length), herbSites=sites(toppings.length);
  const dissolve=$derived(step===3?ease(p,.31,.89):1);
  const amber=$derived(step===3?0:step===4?ease(p,.22,.89):1);
  const diluted=$derived(step===3?.16*dissolve:step===4?.16:step===5?.16+.43*ease(p,.165,.32):step===6?.59+.41*ease(p,.17,.32)-ease(p,.48,.92):0);
  const cook=$derived(step===8?ease(p,.22,.68):step>=9?1:0);
  const heat=$derived(step===3?.39:step===4?.39+.66*ease(p,.04,.26):step===7?.98:step===8?.98-.57*ease(p,.03,.20):step===9?.41*(1-ease(p,.02,.19)):step===10?0:1.05);
  const rolling=$derived(step===3?0:step===4?ease(p,.08,.54):step===5?.92-.42*ease(p,.11,.26):step===6?.54-.39*ease(p,.07,.29)+.85*ease(p,.32,.6)-.42*ease(p,.75,.93):step===7?.55:step===8?.55-.29*ease(p,.04,.28):step===9?.26*(1-ease(p,.04,.26)):0);
  const clock=$derived(2.4*part(p,.29,.88)*Math.PI*2);
  const motion=$derived(step===3?(ease(p,.25,.38)-ease(p,.84,.93)):0);
  const swirl=$derived(motion*Math.sin(clock));
  const addTime=$derived(step===5?part(p,.42,.95):step>5?1:0);
  const garnishTime=$derived(part(p,.03,.93));
  const rawTime=$derived(6*part(p,.055,.924));
  const juice=$derived(step===9?part(p,.19,.95):1);
  const reserveX=224,rim=32;
  function pose(i:number){
    const v=pieces[i],t=part(rawTime-i),move=ease(t,.20,.74),lift=ease(t,.18,.33)-ease(t,.57,.76);
    return {t,x:mix(v.sx,v.x,move),y:mix(v.sy,v.y,move)-17*lift,a:mix(v.sa,v.a,move)-6*lift,k:mix(.82,1,move),face:1-ease(t,.32,.63)};
  }
</script>

{#snippet bubbles()}
  {#each boils as b (b.i)}
    {@const f=(p*(step===8?2.1:3.3)+b.i*.373)%1}
    {@const radius=(1.9+3.0*f)*(rolling+.16)*(1+.43*(b.i%3))}
    {#if rolling>.02 && (b.i%3===0 || rolling>.36)}
      <g transform="translate({146+83*b.x} {120+22*b.y})" opacity={Math.min(1,rolling*2)*(1-ease(f,.76,.98))}>
        {#if f<.76}<path d="M{-radius} 0 Q{-radius*.84} {-radius*1.35} 0 {-radius*.93} Q{radius*.72} {-radius} {radius} 0 Q0 {radius*.68} {-radius} 0Z" fill={amber<.3?'#ebd289':'#bf712e'} stroke={amber<.3?'#bf9e57':'#9a5523'} stroke-width=".8"/>
          <path d="M{-radius*.57} {-.19*radius} q{radius*.08} {-.4*radius} {radius*.45} {-.4*radius}" fill="none" stroke="#ffe0a6" stroke-width="1"/>
        {:else}<ellipse rx={radius*1.1} ry={radius*.4} fill="none" stroke="#e6b370" stroke-width="1.05"/>{/if}
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet sugar()}
  {#if dissolve<1}
    <g transform="translate({142+swirl*6} 121) scale({1-.61*dissolve} {1-.91*dissolve})" opacity={1-ease(dissolve,.70,1)}>
      <path d="M-34 2Q-33 -2 -23 -6 Q-9 -18 -3 -20 Q4 -23 12 -15 Q19 -8 29 -5 Q42 0 34 3 Q19 10 -7 8 Q-31 7 -34 2Z" fill="#e3bd69" stroke="#b39555" stroke-width="1.3"/>
      {#each crystals as c (c.i)}
        <rect x={29*c.x} y={-4+7*c.y-(1-Math.abs(c.x))*9*(1-c.y)/2} width={1.6+c.i%2} height="1.8" rx=".4" fill={['#f5df99','#c8a05d','#f9eabc'][c.i%3]} stroke="none"/>
      {/each}
    </g>
  {/if}
{/snippet}

{#snippet splash(t:number,x:number,y:number)}
  {#each [-1,0,1] as s (s)}
    {@const fly=part(t,.38+.045*(s+1),.66+.045*(s+1))}
    {#if fly>0 && fly<1}<ellipse cx={x+(9+s*23)*fly} cy={y-Math.sin(Math.PI*fly)*(11+4*(s+1))} rx="2.1" ry="2.9" fill="#b36c32" stroke="#854a27" stroke-width=".8"/>{/if}
  {/each}
{/snippet}

{#snippet reserve(t:number,herbs:boolean)}
  <g transform="translate(320 0) scale(-1 1)"><g transform={tipPose(t,320-reserveX,53,rim,71)}>{@render bowl()}</g></g>
  {#each toppings as g,i (g)}
    {#if herbs || g.kind!=='herb'}
      {@const dest=pieces[g.on]}
      {@const a=dest.a*Math.PI/180}
      {@const x=dest.x+g.dx*Math.cos(a)-g.dy*Math.sin(a)}
      {@const y=dest.y+g.dx*Math.sin(a)+g.dy*Math.cos(a)}
      <g transform="translate(320 0) scale(-1 1)"><g transform={feedPose(t,320-reserveX,53,rim,-herbSites[i].x,herbSites[i].y,i/(toppings.length-1),320-x,y)}>
        <g transform="scale(-1 1) rotate({dest.a})">{@render garnish(g)}</g>
      </g></g>
    {/if}
  {/each}
{/snippet}

{@render defs(id)}
{@render burner(146,177,heat)}
<g transform="translate({7*swirl} {-4*motion+2*motion*Math.cos(clock)}) rotate({2.4*swirl} 146 120)">
  <Skillet metalHandle/>
  {@render syrup(amber,diluted,swirl,step===3?ease(p,.13,.30)*(.33+.67*ease(p,.28,.84)):1)}
  {#if step===3}{@render sugar()}{/if}
  {#if step>=4}{@render bubbles()}{/if}
  {#if step===5 && p>.40 && addTime<1}<g transform={tipPose(addTime,136,68,33,71)} opacity={ease(p,.40,.42)}>{@render bowl()}</g>{/if}
  {#if step>5 || (step===5 && p>.4)}
    {#each cookedSlices as site,i (site)}
      <g transform={feedPose(addTime,136,68,33,dishSites[i].x,dishSites[i].y,i/(cookedSlices.length-1),site[0],site[1])} opacity={step===5?ease(p,.40,.42):1}>
        <g transform="rotate({dishSites[i].angle}) scale(.7 .61)">{@render slice(i%2===1)}</g>
      </g>
    {/each}
  {/if}
</g>

{#if step===3}
  {@render pour(part(p,0,.37),155,70,120,'#afd6d9',.54)}
{:else if step===5}
  {@render reserve(0,false)}
  {@render spoonPour(part(p,.02,.40),165,118,'#76482b',false)}
  {@render splash(part(p,.02,.40),165,118)}
{:else if step===6}
  {@render spoonPour(part(p,.02,.41),148,120,'#b4d7da',false)}
  {@render splash(part(p,.02,.41),148,120)}
  {#if p>.69}
    {@const dip=ease(p,.70,.79)}
    {@const lift=ease(p,.82,.96)}
    {@const x=166+7*lift}
    {@const y=120-34*(1-dip)-32*lift}
    {@const coat=ease(p,.79,.82)}
    <g opacity={ease(p,.69,.73)}>
      {#if lift>0}<path d="M{x-10} {y+4} Q{x-11} {y+10} {x-9} 120" fill="none" stroke="#ad642d" stroke-width={3.6-1.6*lift}/>{/if}
      <g transform="translate({x} {y}) scale(.88)">
        {@render spoon()}
        <ellipse rx="13" ry="6.3" transform="rotate(-21)" fill="#a45724" stroke="none" opacity={coat}/>
        <path d="M-9 2q2-4 9-5" fill="none" stroke="#ebba71" stroke-width="1.5" opacity={coat}/>
      </g>
    </g>
  {/if}
{:else if step===7}
  {@const leave=ease(p,.926,.986)}
  <g transform="translate(143 {54-42*leave}) scale(.84 .59) translate(-158 -110)" opacity={1-leave}>{@render tray()}</g>
  {#each pieces as v,i (v)}
    {@const q=pose(i)}
    <g transform="translate({q.x} {q.y}) rotate({q.a}) scale({q.k} {q.k*(i>1?1-.22*Math.sin(q.face*Math.PI):1)})">{@render food(id,i,0,q.face)}</g>
  {/each}
  {#if rawTime<6}
    {@const n=Math.min(5,Math.floor(rawTime))}
    {@const q=pose(n)}
    {@const grip=ease(q.t,.045,.18)-ease(q.t,.76,.91)}
    {@const drop=ease(q.t,.01,.16)-ease(q.t,.82,.98)}
    <g transform="translate({q.x-4+12*(1-drop)} {q.y-3-19*(1-drop)}) rotate(19) scale(.66)" opacity={ease(q.t,0,.065)-ease(q.t,.91,1)}>{@render tongs(1-grip)}</g>
  {/if}
{:else if step>=8}
  {#each pieces as v,i (v)}<g transform="translate({v.x} {v.y}) rotate({v.a})">{@render food(id,i,cook)}</g>{/each}
  {#if step===8}
    {@const closed=ease(p,.025,.21)-ease(p,.57,.73)}
    {@render cover(1-closed,ease(p,.19,.49)*closed)}
    {#if p>.2 && p<.75}<g opacity={ease(p,.20,.25)-ease(p,.68,.75)}>{@render timer('4–5 min',part(p,.21,.65))}</g>{/if}
    {#if p>.70}<g transform="translate(-37 -3)">{@render thermometer(.68+.32*part(p,.73,.975),'63°C')}</g>{/if}
  {:else}
    {#if step===9 && juice<1}
      {@const travel=ease(juice,.25,.69)}
      <g opacity={ease(p,.10,.19)}>{@render lemonSqueeze(juice,mix(111,194,travel),66-8*Math.sin(travel*Math.PI),mix(109,120,travel),.95)}</g>
    {/if}
    <g stroke="#f9dfa2" fill="none" stroke-width="1.35" opacity={step===9?ease(juice,.48,.79):1}>
      <path d="M112 108q4 1 7 .3 m27 25q4 1 5 .4 M190 104l4 -.8"/>
    </g>
    {#if step===10}{@render reserve(garnishTime,true)}{/if}
  {/if}
{/if}
{#if step===4 || step===6 || step===8}
  {@const amount=step===8?ease(p,.3,.5)-.55*ease(p,.76,.96):step===4?amber*.57:rolling*.48}
  <g opacity={amount*.65}>{@render steam(90,91,p)}{@render steam(186,86,p+.24)}</g>
{/if}
