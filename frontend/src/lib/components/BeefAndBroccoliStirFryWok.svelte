<svelte:options namespace="svg" />

<script lang="ts">
  import { burner, wok } from './KitchenWok.svelte';
  import { plate } from './PierogiFood.svelte';
  import { spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { stream } from './CarbonaraFood.svelte';
  import { colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { riceBed } from './CabbageRollFood.svelte';
  import { stir } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { beef, greens, crumbs, sirloin, chip, broccoli, marinadeDish, sauceDish, slurryDish, sauce, slurry } from './BeefAndBroccoliStirFryFood.svelte';

  let {step, progress:p}: {step:number;progress:number} = $props();
  const load=$derived(step===12?part(p,.015,.34):1);
  const spreadLeft=$derived(step===12?ease(p,.34,.45):1);
  const spreadRight=$derived(step===12?ease(p,.55,.66):1);
  const flip=$derived(step===13?4*part(p,.02,.54):step>13?4:0);
  const garlic=$derived(step===13?part(p,.50,.75):step>13?1:0);
  const flour=$derived(step===14?part(p,.17,.42):step>14?1:0);
  const liquid=$derived(step===14?part(p,.39,.62):step>14?1:0);
  const thick=$derived(step===14?ease(p,.68,.94):step>14?1:0);
  const veg=$derived(step===15?part(p,.02,.50):step>15?1:0);
  const fold=$derived(step===14?part(p,.60,.96):step===15?part(p,.475,.95):0);
  const turn=$derived(part(fold,.12,.87)*Math.PI*4);
  const sauceInPan=$derived(ease(liquid,.23,.77));
  const columnX=[-53,-21,13,48];
  const fIndex=$derived(Math.min(3,Math.floor(flip)));
  const beat=$derived(flip-fIndex);
  const serve=$derived(part(p,.07,.89));

  function lift(t:number){ return ease(t,.18,.43)-ease(t,.57,.79); }
  function orbitX(x:number,y:number){return x*Math.cos(turn)-y*3.35*Math.sin(turn);}
  function orbitY(x:number,y:number){return y*Math.cos(turn)+x*.19*Math.sin(turn);}
</script>

{#snippet panSauce(amount:number, glossy:number)}
  {#if amount>0}
    <g transform="scale({Math.sqrt(amount)})">
      <ellipse rx={84-5*glossy} ry={18-1.6*glossy} fill={sauce} stroke="#694128" stroke-width="1.3" />
      <path d="M-64 -3 q9 -6 22 -6 M26 10 q17 -1 28 -4" stroke="#d7a671" stroke-width={1+1.6*glossy} fill="none" opacity={glossy} />
    </g>
  {/if}
{/snippet}

{#snippet pouringDish(kind:'slurry'|'sauce', t:number, visible:number)}
  {@const starchy=kind==='slurry'}
  {@const lipX=starchy?112:186}
  {@const lipY=starchy?72:62}
  {@const endX=starchy?125:159}
  {@const side=starchy?1:-1}
  {@const tilt=ease(t,.04,.24)}
  {@const level=1-ease(t,.24,.76)}
  {@const gone=ease(t,.80,1)}
  {@const stirSlurry=part(p,.014,.165)}
  {#if t<1}
    <g opacity={visible*(1-gone)} transform="translate({lipX-16*side*gone} {lipY-24*gone}) rotate({side*37*tilt}) translate({starchy?-37:43} 0) scale(.87)">
      {#if starchy}
        {@render slurryDish(level)}
        {#if stirSlurry<1}
          {@const a=stirSlurry*2*Math.PI}
          <path d="M-16 0q5 -4 17 -2t14 1" fill="none" stroke="#c6c6b7" stroke-width="1.6" opacity={1-stirSlurry} />
          <g transform="translate({17*Math.cos(a)} {3*Math.sin(a)-15*ease(stirSlurry,.85,1)}) scale(.59)" opacity={1-ease(stirSlurry,.86,1)}>{@render spoon()}</g>
        {/if}
      {:else}{@render sauceDish(level)}{/if}
    </g>
    {@render stream(`M${lipX} ${lipY} Q${endX} ${lipY+10} ${endX} 121`,.175,.78,t,starchy?slurry:sauce,starchy?4.7:6.4)}
  {/if}
{/snippet}

{#if step<16}
  {@render burner(1)}
  <g transform="translate(144 121)">
    {@render wok(1)}
    {#if step===14 && flour>0 && thick<1}
      {@const pool=Math.sqrt(ease(flour,.23,.77))}
      <ellipse cx="-19" rx={27*pool} ry={6*pool} fill={slurry} stroke="none" />
    {/if}
    <g transform="translate({15*(1-sauceInPan)} 0)">{@render panSauce(sauceInPan,thick)}</g>
  </g>
  {#if step===12 && load<1}<g transform={tipPose(load,132,62,47,71)}>{@render marinadeDish(.25)}</g>{/if}
  {#if step===12 && p>.28 && p<.71}
    {@const cross=ease(p,.45,.55)}
    {@const enter=ease(p,.28,.34)}
    {@const leave=ease(p,.66,.71)}
    <g transform="translate({144+mix(-29-23*spreadLeft,27+22*spreadRight,cross)} {120-18*(1-enter+leave)-17*Math.sin(Math.PI*cross)}) scale(.94)" opacity={enter*(1-leave)}>{@render spatula()}</g>
  {/if}
  {#if step===13 && garlic>0 && garlic<1}<g transform={tipPose(garlic,139,68,31,67)}>{@render plate()}</g>{/if}
  {#if step===15 && veg<1}<g transform={tipPose(veg,126,60,44,60)}>{@render colander()}</g>{/if}
  {#if step===13 && flip<4}
    {@const move=ease(beat,.82,1)}
    {@const x=144+mix(columnX[fIndex],columnX[Math.min(3,fIndex+1)],move)}
    {@const under=ease(beat,.035,.23)-ease(beat,.77,.94)}
    <g transform="translate({x+15*(1-under)} {120-11*lift(beat)-17*(1-under)}) rotate({-14*lift(beat)}) scale(.88)" opacity={ease(p,0,.026)-ease(p,.52,.55)}>{@render spatula()}</g>
  {/if}
  {#each beef as s,i (s)}
    {@const t=part(flip-i%4)}
    {@const up=step===13?lift(t):0}
    {@const face=Math.cos(Math.PI*ease(t,.29,.69))}
    {@const brown=step===12?.20*ease(p,.67,.95):face>=0?.20:1}
    {@const inset=i%4===0?23*(1-spreadLeft):i%4===3?-22*(1-spreadRight):0}
    {@const x=144+orbitX(s[0],s[1])+inset}
    {@const y=121+orbitY(s[0],s[1])-13*up}
    {@const landed=ease(load,.24+.36*i/11,.43+.36*i/11)}
    <g transform="{feedPose(load,132,62,47,s[0]/75,s[1]/16,i/11,x,y)} rotate({s[2]+9*Math.sin(turn)+6*up}) scale({mix(.65,.86,landed)} {mix(.65,.86,landed)*face})">
      {@render sirloin(brown,.63-.42*t+.79*thick)}
    </g>
  {/each}
  {#if step>=13 && (step>13 || garlic>0)}
    {#each crumbs as c (c.i)}
      <g transform="{feedPose(garlic,139,68,31,c.x,c.y,c.i/23,144+orbitX(70*c.x,14*c.y),121+orbitY(70*c.x,14*c.y))} scale(.79)">{@render chip(c.i)}</g>
    {/each}
  {/if}
  {#if step===14}
    {#if flour>0 && thick<1}<path d="M126 120 q-8 4 5 6 q12 3 26 -1" fill="none" stroke={slurry} stroke-width="2.5" opacity={ease(flour,.24,.71)*(1-thick)} />{/if}
    {@render pouringDish('slurry',flour,1)}
    {@render pouringDish('sauce',liquid,ease(p,.33,.40))}
  {/if}
  {#if step===15}
    {#each greens as s,i (s)}
      {@const landed=ease(veg,.24+.36*i/5,.43+.36*i/5)}
      <g transform="{feedPose(veg,126,60,44,s[0]/65,s[1]/14,i/5,144+orbitX(s[0],s[1]),120+orbitY(s[0],s[1]))} rotate({s[2]+Math.sin(turn)*23}) scale({mix(.47,.72,landed)})">{@render broccoli(1,ease(fold,.15,.86))}</g>
    {/each}
  {/if}
  {#if step>=14}
    {@render bubbles(p,144,122,67,13,step===14?.83*ease(p,.66,.9):.52)}
    {@render stir(fold)}
  {:else}
    {@render bubbles(p,144,122,66,13,step===12?.52*ease(load,.25,.79):.49)}
  {/if}
  <g opacity={step===12?.5*ease(p,.28,.62):.57}>{@render steam(141,95,p)}</g>
  {#if step===12 && p>=.67}<g opacity={ease(p,.67,.72)}>{@render timer('1 min',part(p,.67,.97))}</g>
  {:else if step===13 && p>=.64}<g transform="translate(217 0)" opacity={ease(p,.64,.73)}>{@render timer('30–60 s',part(p,.69,.97))}</g>
  {:else if step===14 && p>=.61}<g opacity={ease(p,.61,.69)}>{@render timer('≈30 s',part(p,.61,.96))}</g>{/if}
{:else}
  {@const pool=ease(serve,.255,.77)}
  {@const lipY=76+31*ease(serve,.04,.24)}
  <g transform="translate(161 142) scale(1.7 1.65)">{@render plate()}</g>
  <g transform="translate(114 138) scale(.78 1.05)">
    <path d="M-43 2 Q-39 -5 -33 -7 Q-27 -12 -18 -11 Q-6 -19 5 -14 Q14 -17 22 -11 Q31 -12 35 -7 Q47 -4 43 2 Q40 7 28 8 Q15 13 -1 11 Q-17 13 -30 8 Q-42 9 -43 2Z" fill="#efe8d3" stroke="#c6b998" stroke-width="1.2" />
    {@render riceBed(1)}
  </g>
  {#if pool>0}<g transform="translate({mix(165,182,pool)} 141) scale({Math.sqrt(pool)})"><ellipse rx="56" ry="15.5" fill={sauce} stroke="#70472f" stroke-width="1.2" /></g>{/if}
  {#if serve<1}<g transform="{tipPose(serve,157,lipY,53,94)} scale(-1 1)">{@render wok(0)}{@render panSauce(1-ease(serve,.22,.77),1)}</g>{/if}
  {@render stream(`M157 ${lipY} Q165 ${lipY+6} 165 141`,.2,.77,serve,sauce,6.1)}
  {#each beef as s,i (s)}
    {@const down=ease(serve,.24+.36*i/11,.43+.36*i/11)}
    <g transform="{feedPose(serve,157,lipY,53,s[0]/75,s[1]/16,i/11,183+.78*s[0],139+.81*s[1])} rotate({s[2]+9*down}) scale({mix(.48,.88,down)})">{@render sirloin(1,1)}</g>
  {/each}
  {#each greens as s,i (s)}
    {@const down=ease(serve,.24+.36*i/5,.43+.36*i/5)}
    <g transform="{feedPose(serve,157,lipY,53,s[0]/65,s[1]/14,i/5,181+.84*s[0],138+.80*s[1])} rotate({s[2]}) scale({mix(.43,.74,down)})">{@render broccoli(1,1)}</g>
  {/each}
  {#each crumbs as c (c.i)}
    <g transform="{feedPose(serve,157,lipY,53,c.x,c.y,c.i/23,182+48*c.x,140+13*c.y)} scale(.71)">{@render chip(c.i)}</g>
  {/each}
  <g opacity={.65*pool}>{@render steam(178,113,p)}</g>
{/if}
