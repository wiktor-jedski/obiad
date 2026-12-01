<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, counterBase, panToCounter, ripples } from './CarbonaraFood.svelte';
  import { pot } from './MacaroniPieFood.svelte';
  import { cover, steam } from './ChickenCouscousTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { oilMeasure } from './BakedWhiteSausageWithSauerkrautFood.svelte';
  import { pourWater } from './MejadraKitchen.svelte';
  import { feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { seed, lentils, rice, source, liquid, sprinkle, rangeClock } from './KoshariFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const isMixed=$derived(step>=7);
  const doses=$derived(step===4?4:3);
  const filling=$derived(part(p,step===4?.23:.035,step===4?.72:.90)*doses);
  const dose=$derived(Math.min(doses-1,Math.floor(filling)));
  const pour=$derived(filling-dose);
  const level=$derived(step===4||step===8?(dose+ease(pour,.21,.76))/doses:step===5?1-.12*ease(p,.12,.92):step===9?1-.24*ease(p,.385,.94):step===10?.76*(1-ease(p,.29,.93)):0);
  const boiling=$derived(step===4?ease(p,.71,.95):step===5?1-.78*ease(p,.03,.24):step===9?ease(p,.045,.36):step===10?(1-.73*ease(p,.035,.28))*(1-ease(p,.72,.95)):0);
  const stirring=$derived(step===7?part(p,.71,.965):0);
  const turn=$derived(stirring*4*Math.PI);
  const moved=$derived(step===13?ease(p,.05,.43):0);
  const heat=$derived(step===4?ease(p,.16,.42):step===5?1-.70*ease(p,.03,.24):step===10?1-.68*ease(p,.035,.28):step===9?.82+.18*ease(p,.03,.25):.83);
</script>

{#snippet food(isRice:boolean)}
  {@const load=step===4?part(p,0,.33):step===7?part(p,isRice?.18:0,isRice?.43:.26):1}
  {@const flip=step===7 && isRice}
  {@const startX=flip?100:111}
  {@const cooked=isRice?(step===7?.15:step===13?1:.15+(step===10?.85*ease(p,.24,.92):0)):step===4?.10*boiling:step===5?.1+.66*ease(p,.19,.96):step===10?.76+.24*ease(p,.24,.92):step===13?1:.76}
  <!-- Mirroring the second bowl keeps both sources clear of the pan, without mirroring the landing sites. -->
  <g transform={flip?'translate(320 0) scale(-1 1)':undefined}>
    {@render source(load,startX,60,32)}
    {#each isRice?rice:lentils as s (s.i)}
      {@const a=.68*Math.sin(turn)}
      {@const xx=isRice?-s.x:s.x}
      {@const yy=isRice?-s.y:s.y}
      {@const x=146+64*(xx*Math.cos(a)-yy*Math.sin(a))}
      {@const y=120+12*(xx*Math.sin(a)+yy*Math.cos(a))+(isRice?1:-.7)+boiling*(1.9*Math.sin(p*24+s.i*.82))}
      <g transform="{feedPose(load,startX,60,32,s.x,s.y,s.i/(isRice?58:43),flip?320-x:x,y)} rotate({s.angle+13*Math.sin(turn)}) scale({isMixed?.82:.95})">{@render seed(isRice,s.i,cooked)}</g>
    {/each}
  </g>
{/snippet}
<!-- A narrow cutaway on the enamel shows depth. The actual surface and the window empty together. -->
{#snippet windowDepth()}
  <clipPath id="{id}-depth"><rect x="113" y="143" width="66" height="24" rx="8"/></clipPath>
  <g clip-path="url(#{id}-depth)">
    <rect x="113" y="143" width="66" height="24" fill="#dec6a2" stroke="none"/>
    {#if level>0}<path d="M113 {162-level*18} Q130 {163-level*18} 146 {162-level*18} T180 {162-level*18} V168 H113Z" fill="#a2c6c1" stroke="#d5ebe1" stroke-width="1.5"/>{/if}
    <path d="M111 161 q8 -4 15 -3 q10 -4 16 -1 q8 -4 15 -1 q12 -2 23 3 v12 h-69Z" fill={isMixed?'#dcd0a5':'#aaa075'} stroke="#a49674" stroke-width=".8"/>
    {#each [118,127,137,147,157,166,174] as x,i (x)}<g transform="translate({x} {161+(i%2)*2}) rotate({(i%3-1)*25}) scale(.65)">{@render seed(isMixed && i%3!==0,i,.6)}</g>{/each}
  </g>
  <rect x="113" y="143" width="66" height="24" rx="8" fill="none" stroke="#994e39" stroke-width="1.4"/>
  {#if step===8 && level>.97}
    <g opacity={ease(level,.97,1)}>
      <path d="M173 144h13m-13 14h13m-3 -14v14" fill="none" stroke="#493e33" stroke-width="1.25"/>
      <text x="189" y="155" fill="#302b24" stroke="none" font-family="system-ui,sans-serif" font-weight="700" font-size="11">4 cm</text>
    </g>
  {/if}
{/snippet}
{#snippet saucepan()}
  <g transform="translate(146 120) scale(1.2 1.03)">{@render pot('#837563')}</g>
  {#if step===7 && p>.44}<ellipse cx="147" cy="120" rx={64*ease(p,.441,.48)} ry={13*ease(p,.441,.48)} fill="#ddbc69" opacity=".55" stroke="none"/>{/if}
  {@render food(false)}
  {#if isMixed}{@render food(true)}{/if}
  {@render liquid(146,120,71,15,level)}
  {#if level>0 || step===10 || step===13}{@render windowDepth()}{/if}
  {#if boiling>0}
    <g transform="translate(146 120) scale({.69+.38*boiling} {.75+.32*boiling})">{@render ripples(p,Math.min(1,boiling*1.6))}</g>
    <g opacity={Math.min(.86,.8*boiling+.12)}>{@render steam(170,99,p)}</g>
  {/if}
  {#if (step===4 || step===8) && filling>0 && filling<doses}
    <g opacity={ease(pour,0,.11)-ease(pour,.79,.91)}>{@render pourWater(pour,175,119)}</g>
  {/if}
  {#if step===7}
    {#if p>=.33 && p<.54}{@render oilMeasure(part(p,.33,.54),150,120)}{/if}
    {#if p>.45}{@render sprinkle(part(p,.45,.57),107,120,'#fff9e6')}{/if}
    {#if p>.53}{@render sprinkle(part(p,.53,.65),147,118,'#514538')}{/if}
    {#if p>.61}{@render sprinkle(part(p,.61,.75),180,120,'#b18c52',1.18)}{/if}
    {#if stirring>0 && stirring<1}
      {@const down=ease(stirring,0,.08)-ease(stirring,.93,1)}
      <g opacity={Math.min(1,down*2)}><WoodenSpoon x={146+44*Math.sin(turn)} y={117+8*Math.cos(turn)-28*(1-down)} angle={22+16*Math.sin(turn)}/></g>
    {/if}
  {/if}
  {#if step===10 || step===13}
    <g transform="translate(146 120) scale(.80 .65) translate(-146 -120)">{@render cover(step===10?1-ease(p,.04,.32):0,step===10?1-.62*ease(p,.49,.95):.38-.24*ease(p,.44,.94))}</g>
  {/if}
{/snippet}

{#if step===13}
  {@render counterBase(moved,.32*(1-ease(p,.015,.12)))}
  <g transform={panToCounter(moved)}><g transform="translate({146*moved} {-12*Math.sin(Math.PI*moved)})">{@render saucepan()}</g></g>
  {#if moved>.85}<g opacity={ease(moved,.85,1)}>{@render clock(254,63,'5 min',part(p,.43,.98))}</g>{/if}
{:else}
  {@render burner(146,177,heat)}{@render saucepan()}
  {#if step===5}{@render rangeClock(250,61,'15–17 min',part(p,.20,.96))}
  {:else if step===7 && stirring>0}{@render clock(257,40,'3 min',stirring)}
  {:else if step===10 && p>.25}<g opacity={ease(p,.25,.38)}>{@render clock(250,61,'20 min',part(p,.29,.95))}</g>{/if}
{/if}
