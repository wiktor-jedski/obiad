<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { counterBase, panToCounter, fork } from './CarbonaraFood.svelte';
  import { pot, lid, cupPour, bubbles, stream } from './OssobucoFood.svelte';
  import { tin } from './SamlarKariKhmerRedCurryFood.svelte';
  import { oilBottle, thermometer } from './ChickenCouscousTools.svelte';
  import { salt } from './RatatouilleFood.svelte';
  import { powderSpoon } from './FlamicheFood.svelte';
  import { timer } from './PadThai.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { meat, meatSites, thickest, paste, stalk, stems, spices, wholeSpice, ribbon, kerisik } from './BeefRendangFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const leafBits=sites(15), coconut=sites(44), saltBits=sites(15);
  const drySlots={10:.49,11:.50,12:.68,13:.07,14:.63,16:.75} as Record<number,number>;
  const stir=$derived(step in drySlots?part(p,drySlots[step],.96):0);
  const wave=$derived(Math.sin(stir*Math.PI*4)*Math.sin(stir*Math.PI));
  const batch=$derived(part(p,.02,.50));
  const cream=$derived(step===12?ease(p,.084,.257):Number(step>12));
  const water=$derived(step===12?ease(p,.336,.49):Number(step>12));
  const tamarind=$derived(step===12?ease(p,.59,.65):Number(step>12));
  const cooked=$derived(step===11?.36*ease(p,.50,.92):step===12?.36+.08*stir:step===13?.44+.49*ease(p,.16,.94):step===14?.93:step===15?.93+.07*ease(p,.26,.68):Number(step>15));
  const reduction=$derived(step===15?ease(p,.27,.68):Number(step>15));
  const simmer=$derived(step===13?ease(p,.12,.33):step===14?.78:step===15?.72*(1-reduction):0);
  const cover=$derived(step===15?ease(p,.015,.22)-ease(p,.65,.79):0);
  const off=$derived(step===17?ease(p,.48,.76):0);
  const heat=$derived(step===9?.84*ease(p,.20,.63):step<=14?.84:step===15?.84-.48*ease(p,.075,.29):step===17?.36*(1-ease(p,.43,.50)):.36);
  const depth=$derived(cream*(1-reduction)*(.35+.37*water));
  const coat=$derived(step===11?.17*stir:step===12?.17+.1*stir:step===13?.27+.18*stir:step===14?.45+.11*stir:step===15?.56+.44*reduction:Number(step>15));
  const potX=(x:number,y:number)=>160+x*Math.cos(.57*wave)-4.4*y*Math.sin(.57*wave);
  const potY=(x:number,y:number)=>93+y*Math.cos(.57*wave)+x/4.4*Math.sin(.57*wave);
  const color=$derived(`rgb(${168+57*cream-22*tamarind-26*cooked-58*reduction} ${78+99*cream-42*tamarind-24*cooked-40*reduction} ${44+89*cream-48*tamarind-14*cooked-25*reduction})`);
  const dryBase='#7e6753';
  // Lower the lip as the plate tips so the loaded far edge stays in frame.
  const lipY=(t:number,y:number,r:number)=>mix(y,Math.max(y,1.22*r+3),ease(t,.04,.24));
</script>

{#snippet plateOver(t:number,x:number,y:number,r:number)}
  {#if t<1}<g transform={tipPose(t,x,lipY(t,y,r),r,67)} opacity={1-ease(t,.81,.94)}>{@render plate()}</g>{/if}
{/snippet}
{#snippet loadSpices()}
  {@const t=step===10?batch:1}
  {@const y=lipY(t,52,55)}
  {@const spread=step===10?ease(p,.47,.86):1}
  {#if step===10}{@render plateOver(t,140,52,55)}{/if}
  {#if step===10 && spread<1}<g transform="{feedPose(t,140,y,55,-.24,-.25,.25,149,92)} scale({.83+2.55*spread} {.83+.42*spread})" opacity={1-spread*.94}>{@render paste()}</g>{/if}
  {#if spread>0 && reduction<1}
    <ellipse cx="160" cy="93" rx={93*Math.sqrt(spread)} ry={22*Math.sqrt(spread)} fill={color} opacity={Math.min(1,spread*2)*(1-reduction)} stroke="none"/>
    <g opacity={Math.min(1,spread*2)*(1-.68*cream)*(1-reduction)}>{#each coconut as s (s.i)}<path d="m-1.6 .1 2 -1.2 1.5 .8" transform="translate({160+s.x*86*spread} {93+s.y*19*spread}) rotate({s.angle})" fill="none" stroke={s.i%3?'#d68a52':'#98482c'} stroke-width="1.25"/>{/each}</g>
  {/if}
  {#each spices as s,i (s)}
    {@const dx=potX(s[1],s[2])}
    {@const dy=potY(s[1],s[2])}
    <g opacity={1-.58*depth} transform="{feedPose(t,140,y,55,(s[1]+16)/81,s[2]/12,i/10,dx,dy)} rotate({(i%3-1)*21+8*wave}) scale({s[0]==='cinnamon'?.86:.91})">{@render wholeSpice(s[0])}</g>
  {/each}
{/snippet}
{#snippet addMeat()}
  {@const t=step===11?batch:1}
  {@const y=lipY(t,52,63)}
  {#if step===11}{@render plateOver(t,146,52,63)}{/if}
  {#each meatSites as m,i (m)}
    {@const dx=potX(m[0],m[1])}
    {@const dy=potY(m[0],m[1])}
    {@const fall=part(t,.24+i/25,.43+i/25)}
    {@const size=i===thickest?1.06:.83}
    <g transform="{feedPose(t,146,y,63,m[0]/75,m[1]/13,i/9,dx,dy)} rotate({(i%3-1)*8+wave*9}) scale({size*(.62+.38*fall)})">
      {@render meat(cooked,coat,depth)}
      {#if reduction>0}<g opacity={reduction} transform="translate(0 -5) scale(.5)">{@render kerisik(i)}<g transform="translate(8 4)">{@render ribbon(i)}</g></g>{/if}
    </g>
  {/each}
  {#each stems as v,i (v)}
    <g transform="{feedPose(t,146,y,63,-.63+i*.63,-.62,i*.32,potX(v[0],v[1]),potY(v[0],v[1]))} rotate({v[2]+8*wave}) scale({.72+.28*t})" opacity={1-.52*depth-.66*reduction}>
      <svg x="-19" y="-7" width="38" height="14" viewBox="{-91+i*61} -11 61 22" preserveAspectRatio="none" overflow="hidden">{@render stalk(1)}</svg>
    </g>
  {/each}
  {#if depth>0}
    <g opacity={depth*(1-reduction)}><ellipse cx="160" cy="93" rx="93" ry="22" fill={color} opacity=".55" stroke="none"/><path d="M77 91q6 -4 13 -4m44 19q8 1 17 0m55 -17q7 1 14 0" fill="none" stroke="#e9b282" stroke-width="1.9"/></g>
  {/if}
{/snippet}
{#snippet liquids()}
  {@const c=part(p,.015,.29)}
  {@const tip=ease(c,.03,.24)-ease(c,.76,.98)}
  {@const away=ease(c,.78,1)}
  {@const w=part(p,.27,.55)}
  {@const t=part(p,.50,.72)}
  {@const drop=ease(t,.32,.61)}
  {#if c<1}<g transform="translate({118-51*away} {49-17*away}) rotate({101*tip}) scale(.89) translate(-19 0)" opacity={1-away}>{@render tin('coconut',1-ease(c,.24,.77))}</g>
    {@render stream(118,49,131,92,'#fff0d0',8,ease(c,.22,.29)-ease(c,.74,.81))}
  {/if}
  {#if cream>0 && stir<1}<path d="M122 91q10 -6 22 0t21 1q-14 3 -23 1t-17 1m11 -5q9 -1 15 1" fill="none" stroke="#ffeccc" stroke-width={2.8+1.4*cream} opacity={cream*(1-stir)}/>{/if}
  {#if w>0 && w<1}<g opacity={ease(w,0,.09)-ease(w,.91,1)}>{@render cupPour(w,205,44,189,92,'#a8cdd0',1,.84)}</g>{/if}
  {#if t>0 && t<1}<g transform="translate({166+33*ease(t,.63,1)} {49-18*ease(t,.63,1)}) rotate({-37*ease(t,.1,.4)}) scale(.77)" opacity={ease(t,0,.08)-ease(t,.72,1)}>{@render spoon()}</g>{/if}
  {#if t>0 && stir<1}<g transform="translate({166-5*drop+13*stir} {mix(47,93,drop)}) scale({.80+.42*stir} {.80-.45*stir})" opacity={ease(t,0,.08)*(1-stir)}><path d="M-12 2q-3 -5 2 -8q2 -5 9 -3q7 -4 10 2q7 2 4 7q-6 7 -25 2Z" fill="#65402e" stroke="#503326" stroke-width="1.4"/><path d="m-7 -4 4 -1m3 2 5 -2" fill="none" stroke="#a37050" stroke-width="1.6"/></g>{/if}
{/snippet}
{#snippet additions()}
  {@const herb=step===14?part(p,0,.32):1}
  {@const toast=step===14?part(p,.27,.57):1}
  {@const sugar=part(p,.51,.73)}
  {@const mixed=step===14?stir:1}
  {#if step===14}{@render plateOver(herb,139,49,43)}{/if}
  {#each leafBits as s (s.i)}
    {@const mx=mix(-21+s.x*25,72*s.x,mixed)}
    {@const my=mix(-2+s.y*8,14*s.y,mixed)}
    <g transform="{feedPose(herb,139,lipY(herb,49,43),43,s.x,s.y,s.i/14,potX(mx,my),potY(mx,my))} rotate({s.angle*.4+11*wave}) scale(.75)" opacity={1-.65*reduction}>{@render ribbon(s.i)}</g>
  {/each}
  {#if step>14 || toast>0}
    {#if step===14 && toast<1}<g opacity={ease(toast,0,.07)}>{@render plateOver(toast,191,46,43)}</g>{/if}
    {#each coconut as s (s.i)}
      {@const mx=mix(21+s.x*21,76*s.x,mixed)}
      {@const my=mix(-2+s.y*5,16*s.y,mixed)}
      <g transform="{feedPose(toast,191,lipY(toast,46,43),43,s.x,s.y,s.i/43,potX(mx,my),potY(mx,my))} rotate({s.angle+wave*12}) scale({.94-.36*mixed})" opacity={(step===14?ease(toast,0,.07):1)*(1-.57*reduction)}>{@render kerisik(s.i)}</g>
    {/each}
  {/if}
  {#if step===14 && sugar>0 && sugar<1}<g opacity={ease(sugar,0,.07)}>{@render powderSpoon(sugar,163,95,'#fff1c8')}</g>{/if}
  {#if step===14 && sugar>0}<g fill="#f7edce" stroke="none" opacity={ease(sugar,.3,.85)*(1-mixed)}>{#each saltBits as s (s.i)}<ellipse cx={161+9*s.x} cy={95+3*s.y} rx="1.6" ry="1"/>{/each}</g>{/if}
{/snippet}
{#snippet seasoning()}
  {@const dip=ease(p,.02,.14)}
  {@const up=ease(p,.16,.32)}
  {@const st=part(p,.32,.55)}
  {@const su=part(p,.52,.78)}
  {#if p<.34}<g transform="translate({164-18*(1-dip)-33*up} {mix(53,91,dip)-108*up}) rotate({-10*up}) scale(.79)">{@render spoon()}
    {#if dip>.97}<ellipse rx="10" ry="4.7" fill="#754329" stroke="none"/><path d="m-5 -.3 3 -1 m3 .2 2 0" stroke="#ca915b" stroke-width="1.4"/>{/if}</g>{/if}
  {#if st>0 && st<1}{@render salt(127,48,st)}{/if}
  {#if st>0}{#each saltBits as s (s.i)}
    {@const fall=part(st,.11+s.i*.018,.55+s.i*.018)}
    {#if fall>0}<rect x={127+5*s.x+12*s.x*fall} y={mix(50+s.y*2,94+s.y*5,fall*fall)} width="2.1" height="1.5" fill="#fff9e0" stroke="none" opacity={1-.76*stir}/>{/if}
  {/each}{/if}
  {#if su>0 && su<1}{@render powderSpoon(su,180,94,'#f9ebc6')}{/if}
{/snippet}
{#snippet forkTest()}
  {@const test=part(p,.78,.99)}
  {@const down=ease(test,.02,.42)-ease(test,.69,1)}
  {#if test>0 && test<1}<g transform="translate({156+8*(1-down)} {68+30*down}) scale(.84)" opacity={ease(test,0,.08)-ease(test,.90,1)}>{@render fork()}</g>{/if}
  {#if test>.42}<path d="M151 94q4 2 6 1l3 5 -3 2 -5 -3Z" transform="translate({-4*ease(test,.46,.88)} {3*ease(test,.46,.88)})" fill="#935c3b" stroke="#573723" stroke-width=".9"/><path d="M149 95l4 4" fill="none" stroke="#bc8d63" stroke-width="1"/>{/if}
{/snippet}

<!-- The counter and its burner remain fixed in kitchen coordinates as the pot leaves the heat. -->
<g transform="translate(14 0)">{@render counterBase(off,heat)}
  <g transform="{panToCounter(off)} translate({146*off-14} {-13*Math.sin(off*Math.PI)})">
    {@render pot(dryBase)}
    {#if step===9 || step===10}
      {@const oil=step===9?ease(p,.108,.45):1}
      {@const hot=step===9?ease(p,.47,.87):1}
      <g transform="translate(160 93) scale({.98*Math.sqrt(oil)} {Math.sqrt(oil)})" opacity={step===10?1-ease(p,.54,.88):1}><ellipse rx="92" ry="22" fill="#bc9d4e" stroke="#c6a755" stroke-width="1.2"/>
        <g opacity={hot} fill="none" stroke="#f2d794" stroke-width="1.8"><path d="M-78 -3q9 -4 21 -4m7 21q10 3 21 1m51 -23q9 -2 23 0m10 17q8 1 16 -2" transform="translate({1.6*Math.sin(p*29)} 0)"/></g>
      </g>
    {/if}
    {#if step===9}<g transform="translate(160 93) scale(.78) translate(-159 -120)">{@render oilBottle(.48*p)}</g>{/if}
    {#if step>=10}{@render loadSpices()}{/if}
    {#if step>=11}{@render addMeat()}{/if}
    {#if step===12}{@render liquids()}{/if}
    {#if simmer>0}{@render bubbles(p,160,93,87,20,simmer*.86)}{/if}
    {#if step>=14}{@render additions()}{/if}
    {#if step>=10}<g transform="translate(175 69)">{@render steam(p,step===10?.55*stir:.52-.16*off)}</g>{/if}
    {#if stir>0 && stir<1}
      {@const down=ease(stir,0,.12)-ease(stir,.85,1)}
      {@const theta=stir*Math.PI*4}
      <g opacity={Math.min(1,down*4)}><WoodenSpoon x={160+48*Math.sin(theta)} y={93+8*Math.cos(theta)-29*(1-down)} angle={26+17*Math.sin(theta)}/></g>
    {/if}
    {#if step===15}
      {#if cover>0}<g transform="translate({160+50*(1-cover)} {93-78*(1-cover)}) rotate({13*(1-cover)})" opacity={Math.min(1,cover*2.7)}>{@render lid()}</g>{/if}
      {@render forkTest()}
    {:else if step===16}{@render seasoning()}
    {:else if step===17}
      <g transform="translate(-15 -37)">{@render thermometer(.78+.10*ease(p,.025,.27),'63°C')}</g>
    {/if}
  </g>
</g>
{#if step===11 && stir>0}<g opacity={ease(stir,0,.10)}>{@render timer('1 min',stir)}</g>
{:else if step===15 && p>.20}<g opacity={ease(p,.20,.27)}>{@render timer('1–1½ h',part(p,.23,.69))}</g>
{:else if step===17 && off>.85}<g opacity={ease(off,.85,1)}>{@render timer('3 min',part(p,.74,.98))}</g>{/if}
