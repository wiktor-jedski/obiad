<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { cover, thermometer, steam } from './ChickenCouscousTools.svelte';
  import { pot, bubbles } from './OssobucoFood.svelte';
  import { jug } from './AjiFood.svelte';
  import { jet } from './LaksaKingPrawnNoodlesFood.svelte';
  import { measure, landed } from './SzechuanBeefFood.svelte';
  import { timer } from './PadThai.svelte';
  import { plate } from './PierogiFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { oil, pieces, puree, broth, beef } from './LemongrassBeefStewWithNoodlesFood.svelte';
  let { step, progress:p }: { step:number; progress:number } = $props();
  const loads=[[-.62,-.3],[-.18,.48],[.08,-.42],[.44,.36],[.69,-.22]];
  const spices=[
    { start:.21,end:.32,x:126,y:94,color:'#513526',size:.95,dry:false },
    { start:.32,end:.43,x:135,y:94,color:'#513526',size:.95,dry:false },
    { start:.43,end:.54,x:173,y:96,color:'#905332',size:.70,dry:true },
    { start:.54,end:.65,x:196,y:93,color:'#b17c42',size:.70,dry:true }
  ];
  const heat=$derived(step===7?.44*ease(p,.04,.68):step===10?.44+.56*ease(p,.22,.78):step===11?1-.69*ease(p,.04,.34):step===12?.31:.44);
  const rich=$derived(step<11?0:step===11?.68*ease(p,.26,.95):.68+.32*ease(p,.25,.82));
  const brown=$derived(step===9?.17*ease(p,.20,.89):step===10?.17+.68*ease(p,.19,.94):step===11?.85+.15*ease(p,.18,.77):Number(step===12));
  const stock=$derived(step===9?part(p,.65,.82):Number(step>9));
  const liquid=$derived(ease(stock,.28,.8));
  const spread=$derived(step===8?ease(p,.38,.79):Number(step>8));
  const stir=$derived(step===8?part(p,.36,.91):step===9?part(p,.81,.97):0);
  const wave=$derived(Math.sin(stir*Math.PI*4)*Math.sin(stir*Math.PI));
  const boil=$derived(step===10?ease(p,.47,.94):step===11?1-.78*ease(p,.09,.38):step===12?.22:0);
  const lidLift=$derived(step===10?1-ease(p,.02,.37):step===11?0:step===12?ease(p,.015,.29):1);
  const id=$props.id();
</script>

{#snippet stockPour(t:number)}
  {@const tilt=ease(t,.04,.27)}
  {@const empty=ease(t,.27,.76)}
  {@const retreat=ease(t,.80,1)}
  {@const slope=(.595*tilt+5*empty)*(1-retreat)}
  {@const angle=-Math.atan(slope)*180/Math.PI}
  {@const height=-21+185*empty}
  <clipPath id="{id}-jug"><path d="M-37 -43 L27 -42 L20 31 Q5 37 -17 33 L-28 -32Z"/></clipPath>
  {@render jet(t,.27,.715,196,64,168,93,'#a87544',5.5)}
  <g transform="translate({196+26*retreat} {64-11*retreat}) rotate({angle}) scale(.63) translate(40 45)" opacity={ease(t,0,.07)-retreat}>
    {@render jug(0,0,0)}
    {#if empty<1}
      <g clip-path="url(#{id}-jug)">
        <path d="M-50 {height-50*slope} L42 {height+42*slope} V420 H-50Z" fill="#a87544" stroke="none"/>
        <path d="M-50 {height-50*slope} L42 {height+42*slope}" stroke="#e9c691" stroke-width="1.7"/>
      </g>
    {/if}
    <path d="M16 -21h6m-7 9h6m-6 9h5m-6 9h6" fill="none" stroke="#51696a" stroke-width="1.4"/>
  </g>
  <text x="273" y="73" text-anchor="middle" font-size="13" font-weight="bold" fill="#f6e9d0" stroke="none" opacity={ease(t,0,.07)-retreat}>400 ml</text>
{/snippet}
{#snippet oilSurface()}
  {@const first=step===7?landed(part(p,.01,.31)):1}
  {@const second=step===7?landed(part(p,.31,.60)):1}
  {@const warm=step===7?ease(p,.58,.96):1}
  {#if first>0}
    <g transform="translate({143+17*second} 94) scale({(.42*first+.58*second)*(.82+.18*warm)} {.47*first+.53*second})">
      <path d="M-85 1 Q-78 -10 -50 -11 Q-22 -13 2 -13 Q26 -16 49 -11 Q77 -12 85 -3 Q90 4 66 8 Q45 14 9 14 Q-25 16 -52 11 Q-82 10 -85 1Z" fill={oil} stroke="#bb974f" stroke-width="1.2"/>
      <path d="M-68 1q8 -5 19 -5m65 13q18 1 32 -3" fill="none" stroke="#fff0ab" stroke-width="1.9"/>
      {#each [0,1,2] as i (i)}
        <path d="M-18 0q8 -3 15 -1t15 -.6" transform="translate({-38+i*33+3*Math.sin(p*15+i)} {-4+i%2*9})" stroke="#f8dc91" fill="none" stroke-width="1.3" opacity={warm*(.62+.23*Math.sin(p*18+i))}/>
      {/each}
    </g>
  {/if}
{/snippet}
{#snippet pasteLayer()}
  {@const t=step===8?part(p,.015,.38):1}
  {#if step===8 && t<1}<g transform={tipPose(t,149,58,51,67)}>{@render plate()}</g>{/if}
  {#if spread>0}<g transform="translate(160 94) scale({2.84*spread} {1.38*spread})" opacity={1-liquid}>{@render puree(spread)}</g>{/if}
  {#if spread<1}
    {#each loads as pos,i (pos)}
      <g transform="{feedPose(t,149,58,51,pos[0],pos[1],i/4,160+pos[0]*59+wave*pos[1]*18,94+pos[1]*14+wave*pos[0]*4)} scale({.59+.3*spread} {.65-.25*spread})" opacity={1-spread}>{@render puree(spread)}</g>
    {/each}
  {/if}
{/snippet}
{#snippet stockAndSeasonings()}
  {#each spices as s,i (s.start)}
    {@const t=part(p,s.start,s.end)}
    {@const added=landed(t)}
    {#if t>0 && t<1}
      <g opacity={ease(t,0,.09)}>{@render measure(t,s.x,51,s.x,s.y,s.color,s.size,s.dry)}</g>
    {/if}
    {#if added>0 && liquid<1}
      <g transform="translate({s.x} {s.y}) scale({Math.sqrt(added)})" opacity={1-liquid}>
        {#if !s.dry}<ellipse rx={13+4*i} ry="4.7" fill={s.color} stroke="none"/><path d="M-9 -.5q3 -2 6 -1.6" stroke="#936d50" stroke-width="1.35"/>
        {:else}<path d="M-10 2q2 -2 4 -3q3 -6 7 -4q3 -1 4 3l6 4q-9 4 -21 0Z" fill={s.color} stroke="#85603e" stroke-width="1"/><path d="m-4 -.6 1 -.7m5 .2 1 .8m-3 1 1 .4" stroke={i===3?'#e1ba7d':'#bb8857'} stroke-width="1.3"/>{/if}
      </g>
    {/if}
  {/each}
  {#if stock>0 && stock<1}{@render stockPour(stock)}{/if}
{/snippet}

{@render burner(160,181,heat)}
{@render pot('#816c53')}
{#if liquid<1}{@render oilSurface()}{/if}
{#if step>=8 && liquid<1}{@render pasteLayer()}{/if}
{@render broth(liquid,rich)}
{#if step>=9}
  {@const t=step===9?part(p,.006,.219):1}
  {#if t<1}<g transform={tipPose(t,150,55,53,67)}>{@render plate()}</g>{/if}
  {#each pieces as b,i (b)}
    <g transform="{feedPose(t,150,55,53,(b[0]-160)/83,(b[1]-93)/16,i/9,b[0]+wave*(b[1]-93)*.78,b[1]+wave*(160-b[0])*.065+1.6*rich)} rotate({b[2]+10*wave}) scale({b[3]} {b[3]*.86})">{@render beef(brown,liquid*(.90-.45*rich))}</g>
  {/each}
{/if}
{#if step===7 && p<.60}
  {@const t=p<.31?part(p,.01,.31):part(p,.31,.60)}
  {@render measure(t,143,54,143,94,oil,.98)}
{:else if step===9}{@render stockAndSeasonings()}{/if}
{#if step===8}
  <g opacity={ease(p,.41,.69)}>{@render bubbles(p,160,94,73,14,.32)}{@render timer('5 min',part(p,.38,.94))}</g>
{/if}
{#if stir>0 && stir<1}
  {@const reach=ease(stir,0,.12)-ease(stir,.85,1)}
  {@const theta=part(stir,.10,.9)*Math.PI*4}
  <g opacity={Math.min(1,reach*4)}><WoodenSpoon x={160+44*Math.sin(theta)} y={94+7*Math.cos(theta)-28*(1-reach)} angle={22+18*Math.sin(theta)}/></g>
{/if}
{#if boil>0}
  {@render bubbles(p*(.65+boil),160,93,76,15,boil+.08)}
  {#if boil>.28}{@render bubbles(p*1.7+.23,157,94,54,21,.78*(boil-.28))}{/if}
  <g opacity={.38+.55*boil}>{@render steam(99,76,p)}{@render steam(211,77,p+.4)}</g>
{/if}
{#if lidLift<1}
  {@const rattle=(step===10 || step===11)?boil*Math.sin(p*92):0}
  <g transform="translate({160+.55*rattle} {93-.8*Math.abs(rattle)}) scale(1.04 .91) translate(-146 -120)">{@render cover(lidLift,.22+.76*boil)}</g>
{/if}
{#if step===11}<g opacity={ease(p,.07,.29)}>{@render timer('1 h 15 min',part(p,.23,.96))}</g>
{:else if step===12}
  <g opacity={ease(p,.22,.36)}>{@render timer('15 min',part(p,.26,.81))}</g>
  <g transform="translate(160 105) translate(-171 -134)">{@render thermometer(p,'63°C')}</g>
{/if}
