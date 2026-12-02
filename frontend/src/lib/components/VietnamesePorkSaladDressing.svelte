<svelte:options namespace="svg" />
<script lang="ts">
  import Grate from './BeefBanhMiBowlsWithSrirachaMayoCarrotPickledCucumberPrep.svelte';
  import Blender from './AjiBreadSauce.svelte';
  import { jug } from './AjiFood.svelte';
  import { fridge } from './BreadOmeletteLeftovers.svelte';
  import { saucepan } from './PastaCasseroleWithHamFood.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { limeHalf } from './ThaiSteamedFishFood.svelte';
  import { zest } from './ChilliPrawnLinguineFood.svelte';
  import { sesame } from './SesameCucumberSaladFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { dressing, aromatics, spiceSites, seedSites } from './VietnamesePorkSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const limeJuice='#cedb91', syrup='#d6ce84';
  const oils=['#d9b24d','#ad693b','#603b2a'];
</script>

{#snippet chill(t:number,peel:boolean)}
  {@const stage=ease(t,0,.24)}
  {@const seal=ease(t,.25,.49)}
  {@const stash=ease(t,.54,.91)}
  {@const x=mix(mix(peel?208:160,80,stage),218,stash)}
  {@const y=mix(mix(peel?148:128,129,stage),117,stash)-19*Math.sin(Math.PI*stash)}
  {@const sz=mix(mix(peel?.86:1.04,.84,stage),.41,stash)}
  <g transform="translate({155*(1-stage)} 0)" opacity={stage}>{@render fridge()}</g>
  <g transform="translate({x} {y}) scale({sz} {sz*(peel?.90:1)})">{@render bowl()}
    {#if peel}<path d="M-24 -2q7-6 14-6q10-6 18-1q10-2 17 6q-8 7-25 6q-17 1-24-5Z" fill="#bdcc71" stroke="#718b47" stroke-width="1.2"/>
      {#each spiceSites as s (s.i)}<g transform="translate({s.x*21} {s.y*5-3}) rotate({s.angle})">{@render zest(s.i)}</g>{/each}
    {:else}{@render dressing(1)}{/if}
    <g transform="scale(.74 .63) translate(-146 -120)">{@render cover(1-seal,0)}</g>
  </g>
{/snippet}
{#snippet measure(t:number,x:number,y:number,to:number,color:string,size:number,sugar=false)}
  {@const enter=ease(t,0,.16)}
  {@const tilt=ease(t,.16,.34)-ease(t,.72,.90)}
  {@const empty=ease(t,.34,.65)}
  {@const out=ease(t,.82,1)}
  {#if t<1}<g transform="translate({x+29*(1-enter)+35*out} {y-20*(1-enter+out)}) rotate({-49*tilt}) scale({size})" opacity={1-out}>{@render spoon()}
    {#if !sugar}<ellipse rx={11*(1-empty)} ry={4.6*(1-empty)} transform="rotate(-20)" fill={color} stroke="none"/>{:else}
      {#each spiceSites as s (s.i)}{#if t<.31+.012*s.i}<ellipse cx={s.x*10} cy={s.y*3-3} rx="1.65" ry="1.45" fill={s.i%3?'#ebd28f':'#e0bc71'} stroke="none"/>{/if}{/each}
    {/if}
  </g>{/if}
  {#if !sugar}
    {@const head=part(t,.32,.49)}{@const tail=part(t,.64,.81)}
    {#if head>tail}<path d="M{x-7} {y+5}Q{x-12} {y+22} {x-11} {to}" fill="none" stroke={color} stroke-width="3.4" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
  {:else}{#each spiceSites as s (s.i)}
    {@const fall=part(t,.31+s.i*.012,.57+s.i*.012)}
    {#if fall>0 && fall<1}<circle cx={x-5+s.x*(4+6*fall)} cy={mix(y+4,to+s.y*3,fall*fall)} r="1.5" fill="#efcf83" stroke="none"/>{/if}
  {/each}{/if}
{/snippet}
{#snippet stir(t:number,x:number,y:number,width:number)}
  {@const seat=ease(t,0,.1)-ease(t,.88,1)}
  {@const a=part(t,.10,.88)*Math.PI*4}
  {#if seat>0}<g opacity={Math.min(1,seat*3)}><WoodenSpoon x={x+width*Math.sin(a)} y={y+7*Math.cos(a)-38*(1-seat)} angle={22+11*Math.sin(a)}/></g>{/if}
{/snippet}

{#if step===1}
  {@const t=part(p,.58,.98)}
  <g opacity={1-ease(t,0,.24)}><Grate step={7} progress={part(p,0,.58)}/></g>
  {#if p>.58}{@render chill(t,true)}{/if}
{:else if step===2}
  {@const clock=4*part(p,.035,.965)}
  {@const received=(Math.min(3,Math.floor(clock))+ease(clock-Math.min(3,Math.floor(clock)),.33,.75))/4}
  <g transform="translate(144 129) scale(1.09)">{@render saucepan(id,received*.76,limeJuice)}</g>
  <g transform="translate(70 54) scale(.64 .70)">{@render plate()}</g>
  <g transform="translate(246 57) scale(.58 .65)">{@render plate()}</g>
  {#each [0,1,2,3] as i (i)}
    {@const t=part(clock-i)}{@const up=ease(t,.015,.25)}{@const squeeze=ease(t,.26,.50)}{@const set=ease(t,.76,.98)}
    {@const x=mix(mix(47+15*i,142,up),226+13*i,set)}{@const y=mix(mix(50+(i%2)*4,56,up),54+(i%2)*4,set)-9*Math.sin(up*Math.PI)}
    <g transform="translate({x} {y}) rotate({13-154*up+89*set}) scale({(.62+.25*up-.27*set)*(1-.37*squeeze)} {(.60+.25*up-.30*set)*(1+.13*squeeze)})">{@render limeHalf(i<2)}</g>
    {#each [0,1,2,3,4,5,6] as d (d)}{@const fall=part(t,.32+.04*d,.53+.04*d)}
      {#if fall>0 && fall<1}<path d="M0 -3q4 5 1 6q-4 0 -1 -6Z" transform="translate({142+(d%3-1)*(2+6*fall)} {mix(62,129,fall*fall)})" fill="#dbe8a4" stroke="#a4bc76" stroke-width=".7"/>{/if}
    {/each}
  {/each}
{:else if step===3 || step===5}
  {@const syrupScene=step===3}
  {@const boil=syrupScene?ease(p,.50,.92):.0}
  {@const turning=syrupScene?part(p,.47,.97):part(p,.37,.96)}
  {@const spin=turning*Math.PI*4}
  {@render burner(144,178,syrupScene?ease(p,.23,.62):0)}
  <g transform="translate(144 125) scale(1.06)">{@render saucepan(id,.76+.12*(syrupScene?ease(p,.37,.48):1),syrupScene && p<.48?limeJuice:syrup)}</g>
  {#if syrupScene}
    {@render measure(part(p,.02,.28),135,70,126,'',.76,true)}
    {#if p>.25}{@render measure(part(p,.25,.49),169,70,126,'#b3d5d9',.95)}{/if}
    {#each spiceSites as s (s.i)}
      {@const landed=ease(part(p,.02,.28),.57+.012*s.i,.59+.012*s.i)}
      <circle cx={130+s.x*(11+33*turning)+7*Math.sin(spin)*turning} cy={125+s.y*5} r={1.6*landed*(1-ease(p,.50,.82))} fill="#ecce86" stroke="none"/>
      {#if boil>0 && s.i%2===0}{@const f=(s.i*.257+p*7)%1}<ellipse cx={144+s.x*52} cy={124+s.y*10-3*f} rx={1+2.6*f} ry={.8+1.6*f} fill="none" stroke="#f5efc2" stroke-width="1.3" opacity={boil*(1-f)}/>{/if}
    {/each}
    <g opacity={boil}>{@render steam(141,108,p)}</g>
  {:else}
    {@const tip=ease(p,.05,.22)}{@const out=ease(p,.41,.53)}
    {#if out<1}<g transform="translate({111-30*out} {79-23*out}) rotate({25*tip}) scale(.65 .77) translate(-64 0)" opacity={1-out}>{@render plate()}</g>{/if}
    {#each spiceSites as s (s.i)}
      {@const release=.12+.006*s.i}{@const slide=ease(p,release-.09,release)}{@const fall=ease(p,release,release+.13)}
      {@const destX=144+47*(s.x*Math.cos(spin)-s.y*Math.sin(spin))}{@const destY=125+9*(s.x*Math.sin(spin)+s.y*Math.cos(spin))}
      <g transform="translate({mix(111-(38-s.x*28)*(1-slide),destX,fall)} {mix(79+(s.y*6-14*tip)*(1-slide),destY,fall*fall)}) rotate({s.angle+spin*9})">{@render aromatics(s.i%2===0,s.i)}</g>
    {/each}
  {/if}
  {@render stir(turning,144,122,38)}
{:else if step===6}
  {@const clock=3*part(p,.26,.94)}{@const k=Math.min(2,Math.floor(clock))}{@const f=clock-k}{@const pulse=ease(f,.06,.25)-ease(f,.64,.82)}
  {@const fine=(k+ease(f,.10,.73))/3}{@const spin=clock*6*Math.PI}{@const cap=ease(p,.035,.25)}
  <defs><clipPath id="{id}-motor"><rect x="113" y="139" width="90" height="46"/></clipPath><clipPath id="{id}-cap"><rect x="115" y="35" width="78" height="22"/></clipPath></defs>
  <g clip-path="url(#{id}-motor)"><Blender step={8} progress={pulse>.2?.5:0}/></g>
  <g transform="translate({158+pulse*Math.sin(spin)*1.3} 99)">
    {@render jug(0,0,0)}<path d="M-26 -7Q-5 -2 25 -7L20 31q-17 6 -37 2Z" fill={`rgb(${mix(214,181,fine)} ${mix(206,151,fine)} ${mix(132,85,fine)})`} stroke="none"/>
    <ellipse cx="-.5" cy="-7" rx="25.4" ry="4.2" fill={fine>.5?'#c5aa6b':syrup} stroke="none"/>
    {#each spiceSites as s (s.i)}<g transform="translate({s.x*18*Math.cos(spin)+s.y*14*Math.sin(spin)} {12+s.y*15+2*pulse*Math.cos(spin+s.i)}) rotate({s.angle+spin*8}) scale({1-.91*fine})" opacity={1-fine}>{@render aromatics(s.i%2===0,s.i)}</g>{/each}
    <path d="M-17 -6q13 6 32 .3m-25 6q9 4 17 -.7" stroke="#e9cd8c" opacity={pulse} fill="none" stroke-width="2"/>
    <path d="M-23 -22l3 25m35 -13h6m-7 9h6m-6 9h5" stroke="#e4eeea" fill="none" stroke-width="1.3"/>
  </g>
  <g transform="translate({42*(1-cap)} {-18*(1-cap)})" clip-path="url(#{id}-cap)"><Blender step={8} progress={1}/></g>
{:else if step===8}
  {@const tt=part(p,.03,.31)}{@const tilt=ease(tt,.07,.29)}{@const away=ease(tt,.84,1)}{@const stirTime=part(p,.69,.97)}{@const a=stirTime*Math.PI*4}
  {@const load=3*part(p,.32,.70)}{@const measured=Math.min(2,Math.floor(load))}{@const pour=load-measured}
  <g transform="translate(160 128) scale(1.04)">{@render bowl()}{@render dressing(.58+.42*(measured+ease(pour,.47,.8))/3,0,0,(measured+ease(pour,.47,.8))/3)}</g>
  {#if away<1}<g transform="translate({132-39*away} {74-19*away}) rotate({28*tilt}) scale(.61) translate(-66 0)" opacity={1-away}>{@render bowl()}</g>{/if}
  {#each seedSites as s (s.i)}
    {@const start=.15+.009*s.i}{@const slide=ease(tt,start-.13,start)}{@const fall=ease(tt,start,start+.29)}
    <g transform="translate({mix(132+(-39+29*s.x)*(1-slide),160+52*(s.x*Math.cos(a)-s.y*Math.sin(a)),fall)} {mix(74+(s.y*4-16*tilt)*(1-slide),128+10*(s.x*Math.sin(a)+s.y*Math.cos(a)),fall*fall)}) rotate({s.angle+15*a}) scale(.84)">{@render sesame(s.i)}</g>
  {/each}
  {#if p>=.31 && load<3}
    {@const c=oils[measured]}
    {@render measure(pour,165,73,128,c,.94)}
    <!-- Ingredient marks on the oil, fish sauce and soy measures. -->
    <g transform="translate(238 52)" fill={c} stroke="#f1d8a8" stroke-width="1.1" opacity={ease(pour,0,.1)-ease(pour,.8,1)}>
      {#if measured===0}<path d="M-7 0Q-5 -9 4 -11Q8 -3 4 2Q-1 7 -7 0Z M2 5Q8 -2 14 2Q12 10 5 11Z"/>
      {:else if measured===1}<path d="M-15 0Q-3 -13 9 -3L15 -8V7l-6-4Q-4 13 -15 0Z"/><circle cx="-8" cy="-1" r="1.3" fill="#f2d5a5" stroke="none"/>
      {:else}<ellipse cx="-5" cy="-3" rx="7" ry="5"/><ellipse cx="5" cy="4" rx="7" ry="5"/><path d="m-8 -3 4 1m5 5 5 1" fill="none"/>{/if}
    </g>
  {/if}
  {@render stir(stirTime,160,125,41)}
{:else if step===9}{@render chill(p,false)}{/if}
