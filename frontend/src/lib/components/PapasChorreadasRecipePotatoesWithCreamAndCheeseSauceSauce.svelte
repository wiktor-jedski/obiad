<svelte:options namespace="svg" />

<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner, fat } from './CarbonaraFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { butter } from './RadishPieFood.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { steam, plate } from './PierogiFood.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { sites, minutes } from './MejadraKitchen.svelte';
  import { feedPose, tipPose, shavings, strands } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { vegetable, vegetables, sauce, herbs, dairy } from './PapasChorreadasRecipePotatoesWithCreamAndCheeseSauceFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const load=$derived(step===9?part(p,0,.49):1);
  const soft=$derived(step===9?ease(p,.42,.94):Number(step>9));
  const creamIn=$derived(step===11?ease(part(p,0,.34),.27,.74):Number(step>11));
  const stir=$derived(step===9?part(p,.40,.96):step===10?part(p,.51,.95):step===11?part(p,.64,.98):0);
  const turn=$derived(1.12*Math.sin(stir*Math.PI*4)*Math.sin(stir*Math.PI));
  const blended=$derived(step===11?ease(stir,.02,.85):Number(step>11));
  const melted=$derived(step===12?ease(p,.24,.93):0);
  const heat=$derived(step===8?.62*ease(p,0,.20):step===12?.62-.41*ease(p,.025,.28):.62);
  const spiceColors=['#eddaaf','#b3804e','#fffae5','#524338'];
  const doses=sites(15);
  const veggieLip=[127,64];
  const veggieRim=53;
</script>

{#snippet pouringPlate(t:number,x:number,y:number,rim:number)}
  {@const leave=ease(t,.81,1)}
  {#if t<1}<g transform="translate({-5*leave} {-7*leave})" opacity={1-leave}><g transform={tipPose(Math.min(t,.81),x,y,rim,67)}>{@render plate()}</g></g>{/if}
{/snippet}
{#snippet stirring()}
  {@const dip=ease(stir,0,.10)-ease(stir,.87,1)}
  {@const phi=4*Math.PI*stir}
  {#if dip>0}<g opacity={Math.min(1,dip*3)}><WoodenSpoon x={146+51*Math.cos(phi)} y={117+13*Math.sin(phi)-38*(1-dip)} angle={15+26*Math.cos(phi)} /></g>{/if}
{/snippet}
{#snippet spice(j:number,t:number,spread:number)}
  {@const x=105+j*27}
  {@const gone=ease(t,.73,1)}
  {@const tilt=ease(t,.025,.28)}
  {#if t<1}
    <g opacity={1-gone} transform="translate(0 {-25*gone})">
      {#if j===3}{@render shaker(x,true,t)}
      {:else}<g transform="translate({x} 59) rotate({37*tilt}) scale(.67)">{@render spoon()}
        <path d="M-12 -1 Q-9 -6 -3 -7 Q0 -10 6 -8 Q11 -8 12 -5 Q9 -.6 4 1 Q-5 5 -11 3Z" fill={spiceColors[j]} stroke="#aa956c" stroke-width=".8" opacity={1-ease(t,.18,.55)} />
      </g>{/if}
    </g>
  {/if}
  {#each doses as s (s.i)}
    {@const at=.16+.021*s.i}
    {@const fall=part(t,at,at+.24)}
    {@const a=j*1.6+turn}
    {@const tx=mix(x+13*s.x,146+73*(s.x*Math.cos(a)-s.y*Math.sin(a)),spread)}
    {@const ty=mix(121+s.y*3,120+21*(s.x*Math.sin(a)+s.y*Math.cos(a)),spread)}
    {#if fall>0}<ellipse cx={mix(x+5*s.x,tx,fall)} cy={mix((j===3?64:58)+2*s.y,ty,fall*fall)} rx={1.6-.42*spread} ry={1.05-.27*spread} fill={spiceColors[j]} stroke={j===2?'#aa997b':'#886c50'} stroke-width=".35" opacity={1-.43*spread-.40*blended} />{/if}
  {/each}
{/snippet}
{#snippet looseAdditions(cheese:boolean,t:number)}
  {@const list=cheese?strands:herbs}
  {@const lipX=cheese?153:132}
  {@const rim=cheese?40:25}
  {@render pouringPlate(t,lipX,63,rim)}
  {#each list as s (s.i)}
    {@const a=(cheese?0:1.9)+turn}
    {@const dx=s.x*Math.cos(a)-s.y*Math.sin(a)}
    {@const dy=s.x*Math.sin(a)+s.y*Math.cos(a)}
    {@const x=mix(lipX+26*s.x,146+76*dx,blended)}
    {@const y=mix(117+8*s.y,120+20*dy,blended)}
    {@const dissolve=cheese?ease(melted,.12*(s.i%4),.70+.09*(s.i%4)):0}
    {#if dissolve<1}
      <g transform={feedPose(t,lipX,63,rim,s.x,s.y,s.i/(list.length-1),x,y)}>
        <g transform="rotate({s.angle+turn*27}) scale({cheese?.86-.57*dissolve:.87})" opacity={1-dissolve}>
          {#if cheese}{@render shavings(s.i)}
          {:else}<path d={s.i%2?'M-3 -1.5 l1.6 -1.9 1.4 1.2 1.8 -.1 .5 2.2 -1.2 1.3 -2.7 -.6Z':'m-2.7 .1 4.2 -2.3 1.4 1.3 -1.5 2.3 -3.1 .7Z'} fill={s.i%3?'#5c8646':'#87a657'} stroke="#4a7142" stroke-width=".65" />{/if}
        </g>
      </g>
    {/if}
    {#if dissolve>0 && dissolve<1}<ellipse cx={x} cy={y} rx={2.2+4*dissolve} ry={1.05+dissolve} fill="#ffdfa6" stroke="none" opacity={.75*Math.sin(dissolve*Math.PI)} />{/if}
  {/each}
{/snippet}

{@render burner(146,177,heat)}
<Skillet />
{#if step===8}
  {@const drop=part(p,.12,.29)}
  {@const butterGone=ease(p,.29,.80)}
  {@const spoonGone=ease(p,.18,.35)}
  {@const bottle=part(p,.27,.87)*.3}
  {@const oil=ease(bottle,.054,.21)}
  {@const pool=.49*butterGone+.51*oil}
  {#if pool>0}<g transform="translate({mix(135,146,pool)} 120) scale({Math.sqrt(pool)} {Math.sqrt(pool)}) translate(-146 -120)">{@render fat(1)}</g>{/if}
  {#if spoonGone<1}<g transform="translate({128+62*spoonGone} {64-43*spoonGone}) rotate({-37*ease(p,.035,.15)}) scale(.86)" opacity={1-spoonGone}>{@render spoon()}</g>{/if}
  {#if butterGone<1}<g transform="translate({mix(126,125,drop)} {mix(59,121,drop*drop)}) rotate({-12*drop}) scale({.79*(1-butterGone)} {.79*(1-butterGone)})">{@render butter()}</g>{/if}
  {#if p>=.27}{@render oilBottle(bottle)}{/if}
  {#if pool>.13}{@render bubbles(p,143,120,54,9,.49*butterGone)}{/if}
{:else}
  {@render fat(1)}
  {#if soft>0}
    <g transform="translate(146 120) scale({Math.sqrt(soft)*(.81+.19*creamIn)} {Math.sqrt(soft)*(.78+.22*creamIn)})">{@render sauce(blended,melted)}</g>
  {/if}
  {#if creamIn>0 && blended<1}
    <g transform="translate({mix(157,146,creamIn)} 119) scale({Math.sqrt(creamIn)} {Math.sqrt(creamIn)})" opacity={1-blended}>
      <path d="M-68 1 Q-75 -6 -43 -13 Q-15 -18 13 -14 Q37 -20 56 -11 Q48 -8 70 -5 Q81 3 53 6 Q56 12 23 13 Q2 18 -16 12 Q-35 16 -42 10 Q-72 9 -68 1Z" fill={dairy} stroke="#debda0" stroke-width="1.2" />
      <path d="M-53 4 q26 -14 40 -8 t32 3 q14 -4 23 -4 M-19 7 q18 -4 30 1" fill="none" stroke="#e9b38b" stroke-width="2.6" />
    </g>
  {/if}
  {#if step===9}{@render pouringPlate(load,veggieLip[0],veggieLip[1],veggieRim)}{/if}
  {#each vegetables as s (s.i)}
    {@const x=146+77*(s.x*Math.cos(turn)-s.y*Math.sin(turn))}
    {@const y=120+22*(s.x*Math.sin(turn)+s.y*Math.cos(turn))}
    <g transform={feedPose(load,veggieLip[0],veggieLip[1],veggieRim,s.x,s.y,s.i/(vegetables.length-1),x,y)}>
      <g transform="rotate({s.angle+turn*27}) scale({mix(.65,.94,part(load,.23,.78))*(1-.28*blended)} {mix(.65,.94,part(load,.23,.78))*(1-.28*blended)})" opacity={1-.27*blended}>{@render vegetable(s.i,soft)}</g>
    </g>
  {/each}
  {#if step>=10}
    {#each spiceColors as color,j (color)}
      {@const start=.014+j*.132}
      {#if step>10 || p>=start}{@render spice(j,step===10?part(p,start,start+.185):1,step===10?ease(stir,.05,.79):1)}{/if}
    {/each}
  {/if}
  {#if step===11 && p<.34}{@render cupPour(part(p,0,.34),159,119,dairy,.92,64)}{/if}
  {#if step===12 || (step===11 && p>.31)}{@render looseAdditions(false,step===12?1:part(p,.31,.54))}{/if}
  {#if step===12 || (step===11 && p>.52)}{@render looseAdditions(true,step===12?1:part(p,.52,.78))}{/if}
  {#if step<=11}{@render stirring()}{/if}
  {#if soft>0}
    {@render bubbles(p,146,120,73,17,(step===12?.63-.43*melted:.40)*soft)}
    <g transform="translate(148 97)">{@render steam(p,soft*(step===12?.67-.33*melted:.54))}</g>
  {/if}
  {#if step!==11}
    {@const show=step===9?ease(p,.50,.66):step===10?ease(p,.72,.84):ease(p,.23,.39)}
    {#if show>0}<g opacity={show}>{@render minutes(step===9?7:step===10?2:3,77,49)}</g>{/if}
  {/if}
{/if}
