<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import SoupVessel from './SoupVessel.svelte';
  import { burner, counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { steam, bubbles } from './PierogiFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { coin, garlic, herb, oil, coins, cloves, herbs, pairs, inPot, boiled } from './ChorizoSoftBoiledEggSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const tubers=inPot.filter(v=>v.kind==='potato');
  const dishX=235,dishY=134;
  const sidePan=96,sideScale=.78;
  const plateX=(i:number)=>dishX+(i%5-2)*18+Math.floor(i/5)*4;
  const plateY=(i:number)=>dishY+(Math.floor(i/5)-.5)*10+Math.cos(i)*2;
  const stirAngle=(v:number,spin:number)=>v*2.4+spin*2*Math.PI;
</script>
{#snippet chorizo(i:number,x:number,y:number,a:number,s:number,crisp:number)}
  <g transform="translate({x} {y}) rotate({a}) scale({s})">{@render coin(i,crisp)}</g>
{/snippet}
{#snippet simmeringPot()}
  <g transform="translate(258 64) scale(.48) translate(-160 -112)">{@render burner(160,172,.83)}<SoupVessel fill="#9fc6c9"/>
    {#each tubers as v (v.i)}<g transform="translate({160+v.x} {111+v.y}) rotate({v.a})">{@render boiled(v)}</g>{/each}
    <ellipse cx="160" cy="112" rx="60" ry="15" fill="#b4d2cc" stroke="none" opacity=".37"/>{@render bubbles(p,.8)}<g transform="translate(160 93)">{@render steam(p,.8)}</g>
  </g>
{/snippet}
{#snippet restingCoins(leave:number)}
  <g transform="translate({128*leave} 0)"><g transform="translate({dishX} {dishY+3}) scale(.72 .85)">{@render plate()}</g>
    {#each coins as v (v.i)}{@render chorizo(v.i,plateX(v.i),plateY(v.i),v.a+12,1.02,1)}{/each}
  </g>
{/snippet}
{#snippet garlicAt(i:number,x:number,y:number,angle:number,soft:number)}<g transform="translate({x} {y}) rotate({angle}) scale(1.11)">{@render garlic(i,soft)}</g>{/snippet}
{#snippet vinegarDose(t:number, x:number,y:number)}
  {@const reach=ease(t,0,.2)-ease(t,.78,1)}
  {@const tip=ease(t,.20,.40)-ease(t,.72,.83)}
  {@const level=1-ease(t,.33,.72)}
  {#if t>0 && t<1}
    <g transform="translate({x+32*(1-reach)} {y-24*(1-reach)}) rotate({-44*tip}) scale(.84)" opacity={reach}>{@render spoon()}
      {#if level>0}<ellipse cx={-3*(1-level)} rx={10.7*level} ry={4.2*Math.sqrt(level)} fill="#a25a36" stroke="none"/>{/if}
    </g>
    {@render stream(x-8,y+7,x-11,120,'#ae653e',3.3,ease(t,.32,.40)-ease(t,.67,.75))}
  {/if}
{/snippet}

{#if step===10}
  {@const load=part(p,0,.46)}
  {@const crisp=ease(p,.42,.90)}
  {@const flip=part(p,.45,.82)}
  {@render simmeringPot()}
  {@render burner(146,177,.92)}<Skillet/>{@render oil(ease(p,.27,.87))}
  <g transform={tipPose(load,113,67,46,86)}>{@render plate()}</g>
  {#each coins as c (c.i)}
    {@const nearby=ease(flip,c.i/14,c.i/14+.24)}
    {@const turn=Math.sin(Math.PI*nearby)}
    <g transform={feedPose(load,113,67,46,c.x/68,c.y/20,c.i/(coins.length-1),146+c.x,120+c.y)}>
      <g transform="translate(0 {-5.6*turn}) rotate({c.a+16*turn}) scale(1.11 {1.12-.69*turn})">{@render coin(c.i,crisp)}</g>
    </g>
    {#if crisp>0 && p<.95}<g transform="translate({146+c.x} {120+c.y})" fill="none" stroke="#e9b765" stroke-width="1" opacity={crisp*(1-ease(p,.86,.95))}>
      <ellipse cx="-9.5" cy="2" rx={1.2+(p*5+c.i*.21)%1*1.6} ry="1.1"/><ellipse cx="7" cy="6" rx="1.3" ry=".8"/>
    </g>{/if}
  {/each}
  {#if p>.40 && p<.86}
    {@const reach=ease(p,.40,.48)-ease(p,.79,.86)}
    <g opacity={reach}><WoodenSpoon x={90+111*flip} y={123-13*Math.sin(flip*4*Math.PI)-39*(1-reach)} angle={35+7*Math.sin(flip*4*Math.PI)}/></g>
  {/if}
  <g opacity={ease(p,.39,.51)}>{@render clock(69,49,'1–2 min',crisp)}</g>
{:else if step===11}
  {@const setup=ease(p,0,.18)}
  {@const cx=mix(146,sidePan,setup)}
  {@const s=mix(1,sideScale,setup)}
  {@const t=5*part(p,.18,.94)}
  {@const k=Math.min(4,Math.floor(t))}
  {@const f=t-k}
  {@const fly=ease(f,.17,.59)}
  {@const slip=ease(f,.59,.72)}
  {@const back=ease(f,.74,1)}
  {@const nx=Math.min(4,k+1)}
  {@const tx=(plateX(k)+plateX(k+5))*.5}
  {@const ty=dishY-8}
  {@const mx=mix(cx+s*pairs[k][0],tx,fly)}
  {@const my=mix(120+s*pairs[k][1],ty,fly)-44*Math.sin(Math.PI*fly)}
  <g opacity={1-setup}>{@render simmeringPot()}</g>
  <g transform="translate({cx} 120) scale({s}) translate(-146 -120)">{@render burner(146,177,.47)}<Skillet/>{@render oil(1)}</g>
  <g transform="translate({dishX+159*(1-setup)} {dishY+3}) scale(.72 .85)">{@render plate()}</g>
  {#if p<.975}<g transform="translate({mix(mx,cx+s*pairs[nx][0],back)+26*(1-setup)} {mix(my+3,120+s*pairs[nx][1]+3,back)-26*Math.sin(Math.PI*back)-35*(1-setup)}) rotate({-23*slip*(1-back)}) scale(.85)" opacity={setup*(1-ease(p,.93,.975))}>{@render slotted()}</g>{/if}
  {#each coins as v (v.i)}
    {@const carry=ease(t-v.pair,.17,.59)}
    {@const slide=ease(t-v.pair,.59,.72)}
    {@const dest=v.pair+(v.i%2)*5}
    {@const offset=v.i%2?7:-7}
    {@render chorizo(v.i,mix(mix(cx+s*v.x,(plateX(v.pair)+plateX(v.pair+5))*.5+offset,carry),plateX(dest),slide),mix(mix(120+s*v.y,ty-1+(v.i%2?2:-2),carry)-44*Math.sin(Math.PI*carry),plateY(dest),slide*slide),v.a+12*slide,mix(1.11*s,1.02,carry),1)}
  {/each}
  {#if fly>0 && fly<1}{#each [-5,5] as dx,i (dx)}{@const d=(fly*2+i*.55)%1}<ellipse cx={mx+dx} cy={my+6+13*d} rx="1.2" ry="2.3" fill="#bb7338" stroke="none" opacity={Math.sin(Math.PI*d)*(1-fly)}/>{/each}{/if}
{:else if step===12}
  {@const setup=ease(p,0,.19)}
  {@const load=part(p,.19,.56)}
  {@const stir=ease(p,.52,.94)}
  {@const cx=mix(sidePan,146,setup)}
  {@const s=mix(sideScale,1,setup)}
  <g transform="translate({cx} 120) scale({s}) translate(-146 -120)">{@render burner(146,177,.43)}<Skillet/>{@render oil(1)}</g>
  {#if setup<1}{@render restingCoins(setup)}{/if}
  <g transform="translate({-125*(1-setup)} 0)" opacity={setup}><g transform={tipPose(load,113,75,29,71)}>{@render bowl()}</g>
    {#each cloves as v (v.i)}
      {@const radius=30+v.i*6}
      {@const angle=stirAngle(v.i,.86*stir)}
      <g transform={feedPose(load,113,75,29,v.x,v.y,v.i/5,146+radius*Math.cos(angle),120+radius*.26*Math.sin(angle))}>
        {@render garlicAt(v.i,0,0,v.angle+42*stir,stir)}
      </g>
    {/each}
  </g>
  {#if p>.46 && p<.98}
    {@const reach=ease(p,.46,.54)-ease(p,.92,.98)}
    <g opacity={reach}><WoodenSpoon x={146+47*Math.cos(stir*5.40)} y={122+12*Math.sin(stir*5.40)-33*(1-reach)} angle={30+14*Math.cos(stir*5.40)}/></g>
  {/if}
  {@render clock(253,50,'1 min',stir)}
{:else if step===13}
  {@const move=ease(p,.025,.21)}
  {@const pour1=part(p,.22,.38)}
  {@const pour2=part(p,.39,.55)}
  {@const add=part(p,.53,.76)}
  {@const stir=ease(p,.72,.96)}
  {@const liquid=.5*ease(pour1,.33,.72)+.5*ease(pour2,.33,.72)}
  {@render counterBase(move,.43*(1-move))}
  <g transform={panToCounter(move)}><g transform="translate({146*move} {-7*Math.sin(Math.PI*move)})">
    <Skillet/>{@render oil(1,liquid)}
    {#if liquid>0 && stir<1}<g opacity={.88*(1-stir)} fill="#994f30" stroke="none"><ellipse cx="124" cy="120" rx={18*ease(pour1,.33,.72)} ry={4.5*ease(pour1,.33,.72)}/><ellipse cx="161" cy="120" rx={15*ease(pour2,.33,.72)} ry={4.4*ease(pour2,.33,.72)}/></g>{/if}
    {#each cloves as v (v.i)}
      {@const radius=30+v.i*6}
      {@const angle=stirAngle(v.i,.86+.79*stir)}
      {@render garlicAt(v.i,146+radius*Math.cos(angle),120+radius*.26*Math.sin(angle),v.angle+42+34*stir,1)}
    {/each}
    {#if p>.50}
      {@const appear=ease(p,.50,.54)}
      <g opacity={appear}><g opacity={1-ease(add,.81,1)} transform={tipPose(add,130,65,28,71)}>{@render bowl()}</g>
        {#each herbs as v (v.i)}
          {@const a=v.i*2.4+stir*5}
          {@const r=12+55*Math.sqrt(v.i/26)}
          <g transform={feedPose(add,130,65,28,v.x,v.y,v.i/25,mix(134+v.x*19,146+Math.cos(a)*r,stir),mix(119+v.y*5,120+Math.sin(a)*r*.23,stir))}>{@render herb(v.i)}</g>
        {/each}
      </g>
    {/if}
    {@render vinegarDose(pour1,135,68)}{@render vinegarDose(pour2,172,66)}
    {#if p>.69 && p<.995}
      {@const reach=ease(p,.69,.76)-ease(p,.94,.995)}
      <g opacity={reach}><WoodenSpoon x={146+44*Math.cos(5*stir)} y={123+12*Math.sin(5*stir)-37*(1-reach)} angle={29+14*Math.sin(stir*5)}/></g>
    {/if}
  </g></g>
{/if}
