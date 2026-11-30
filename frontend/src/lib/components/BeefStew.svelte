<svelte:options namespace="svg" />

<script lang="ts">
  import Prep from './BeefStewPrep.svelte';
  import Pan from './BeefStewPan.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { lid, bay, stream, bubbles } from './OssobucoFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { timer } from './PadThai.svelte';
  import { part, ease, mix, spoon, bowl } from './ZucchiniKitchen.svelte';
  import { water, kettle, stew, roots, coin, cube, seasonSpecks } from './BeefStewFood.svelte';
  let {step, progress: p}: {step: number; progress: number} = $props();
  const id = $props.id();
  const pinch = Array.from({length:28},(_,i)=>i);
</script>

{#snippet addWater()}
  {@const tilt = ease(p,.07,.27)-ease(p,.79,.96)}
  {@const add = ease(p,.27,.78)}
  {@const flow = ease(p,.24,.31)-ease(p,.74,.81)}
  {@const leave = ease(p,.82,1)}
  {@const lipX = 217-22*tilt+13*leave}
  {@const lipY = 30+24*tilt-7*leave}
  {@render stew(.37+.61*add,.08+.08*add,0)}
  {@render stream(lipX,lipY,189,90,water,4.6,flow)}
  <g transform="translate({lipX} {lipY}) rotate({-43*tilt}) scale(.52) translate(66 42)" opacity={1-leave}>
    {@render kettle(.67*(1-add),.72,p,`${id}-hot`,tilt)}
  </g>
  <g transform="translate(161 77) scale(.82)">{@render steam(p,.4+.4*add)}</g>
{/snippet}

{#snippet saltOrHerbs(t: number, x: number, herb: boolean, sprinkle = false)}
  {@const tip = ease(t,.06,.33)}
  {@const leave = ease(t,.65,.96)}
  {@const color = herb ? '#7e884e' : '#f8ead3'}
  {#if t<1}
    <g opacity={1-leave}>
      {#if sprinkle}{@render shaker(x,false,t)}
      {:else}
        <g transform="translate({x+32*leave} {53-45*leave}) rotate({40*tip}) scale(.8)">
          {@render spoon()}
          {#each pinch as i (i)}
            {@const remaining = 1-ease(t,.20+i*.011,.27+i*.011)}
            <path d={herb ? 'M-1.6 .8 l1.2 -1.6 2 -.3 -.7 1.8Z' : 'M-1 0 l1 -1.2 1.3 1 -1 1Z'} fill={color} stroke="none" opacity={remaining} transform="translate({(i*7%21)-10} {-2-i%4}) rotate({i*33})" />
          {/each}
        </g>
      {/if}
    </g>
  {/if}
  {#each pinch as i (i)}
    {@const f = ease(t,.2+i*.011,.43+i*.012)}
    {#if f>0 && f<1}<path d={herb ? 'M-1.7 .6 l1.3 -2 2.3 -.2 -.6 1.9Z' : 'M-1.2 .1 l.9 -1.1 1.3 .8 -.8 1.4Z'} fill={color} stroke="none" transform="translate({mix(x+(i*3%13)-6,117+i*17%86,f)} {mix(sprinkle ? 62 : 54,86+i*7%19,f*f)}) rotate({i*21+45*f})" />{/if}
  {/each}
{/snippet}

{#snippet addSpices()}
  {@const tilt = ease(p,.05,.22)}
  {@const remove = ease(p,.54,.73)}
  {@render stew(.98,.16,0)}
  {#if remove<1}<g transform="translate({132-65*remove} {47-38*remove}) rotate({12*tilt}) scale(.85 .68)" opacity={1-remove}>{@render plate()}</g>{/if}
  {#each [[100,94],[177,98]] as xy,i (xy)}
    {@const fall = ease(p,.09+i*.07,.23+i*.07)}
    <g transform="translate({mix(94+9*i,xy[0],fall)} {mix(39+2*i,xy[1],fall*fall)})"><circle r="3" fill="#554534" stroke="#48382a" stroke-width="1" /><circle cx="-.8" cy="-.8" r=".8" fill="#ae8962" stroke="none" /></g>
  {/each}
  {@const leafy = ease(p,.19,.39)}
  <g transform="translate({mix(116,181,leafy)} {mix(38,87,leafy*leafy)}) rotate({-42+19*leafy}) scale(.8)">{@render bay()}</g>
  {#each roots as xy,i (xy)}
    {@const fall = ease(p,.29+i*.038,.46+i*.038)}
    <g transform="translate({mix(133+(i%3)*15,xy[0],fall)} {mix(41+Math.floor(i/3)*8,xy[1],fall*fall)}) rotate({i*23-41-20*(1-fall)}) scale(.7 .66)">{@render coin()}</g>
  {/each}
  {#if p>.58}{@render saltOrHerbs(part(p,.59,.98),170,false)}{/if}
  <g transform="translate(158 76) scale(.72)">{@render steam(p,.55)}</g>
{/snippet}

{#snippet potLid(open: number)}
  <g transform="translate({160+53*open} {97-57*open}) rotate({-6*open}) scale({1.02-.14*open} {1.24-.72*open})">{@render lid()}</g>
{/snippet}

{#snippet simmer()}
  {@const close = ease(p,.02,.22)-ease(p,.48,.59)+ease(p,.74,.86)}
  {@const cook = ease(p,.14,.95)}
  {@const stir = part(p,.55,.72)*Math.PI*2}
  {@render burner(160,180,.31)}
  {@render stew(.98-.04*cook,.16+.39*cook,1,stir)}
  {@render bubbles(p,160,94,83,17,.42*(1-close))}
  <g transform="translate(158 79) scale(.72)">{@render steam(p,.55*(1-close))}</g>
  {@render potLid(1-close)}
  {#if p>.56 && p<.74}<g opacity={ease(p,.56,.61)-ease(p,.69,.74)}><WoodenSpoon x={158+43*Math.sin(stir)} y={95+7*Math.cos(stir)} angle={36+8*Math.sin(stir)} /></g>{/if}
  <g transform="translate(239 91) scale(.35 .75)">{@render steam(p,.8*close)}</g>
  <g transform="translate(0 3) scale(.87)">{@render timer('2½ h+',cook)}</g>
{/snippet}

{#snippet thicken()}
  {@const open = ease(p,.015,.27)}
  {@const reduced = ease(p,.24,.89)}
  {@const dip = ease(p,.52,.66)}
  {@const raise = ease(p,.71,.89)}
  {@const x = 138+12*dip+16*raise}
  {@const y = 93-24*(1-dip)-29*raise}
  {@render burner(160,180,.39)}
  {@render stew(.94-.26*reduced,.55+.45*reduced,1)}
  {@render bubbles(p,160,94,79,16,open*(.76-.30*reduced))}
  <g transform="translate(158 78)">{@render steam(p,.85*open)}</g>
  {#if open<1}<g opacity={1-ease(open,.68,1)}>{@render potLid(open)}</g>{/if}
  {#if p>.48}
    <g opacity={ease(p,.48,.56)}>
      <WoodenSpoon {x} {y} angle={38} />
      <g transform="translate({x} {y}) rotate(38)" opacity={dip}>
        <path d="M-7 -8 Q-1 -13 6 -8 Q11 -2 5 2 Q-2 6 -7 2Z" fill="#8a4b30" stroke="none" /><path d="M-4 -5 l5 -2" fill="none" stroke="#ce9463" stroke-width="1.7" />
      </g>
      {#if raise>0}<path d="M{x-1} {y+4} q-1 {4+5*raise} 0 {8+8*raise}" fill="none" stroke="#8a4b30" stroke-width="3.4" />{/if}
    </g>
  {/if}
{/snippet}

{#snippet pepperMill(t: number)}
  {@const twist = Math.sin(t*Math.PI*7)}
  <g transform="translate({145+19*t} {63+1.6*twist}) rotate(-7)">
    <path d="M-9 -34 Q-12 -27 -7 -23 Q-5 -15 -10 -10 Q-14 -7 -12 0 Q0 5 12 0 Q13 -6 9 -10 Q5 -16 8 -23 Q12 -29 9 -34Z" fill="#895c3f" />
    <path d="M-10 -9 q10 4 20 0 m-21 7 q11 4 22 0" fill="none" stroke="#bf8d60" />
    <g transform="scale({.91+.09*Math.cos(t*Math.PI*7)} 1)"><path d="M-10 -32 Q-17 -38 -10 -45 Q0 -53 10 -46 Q17 -41 11 -33 Q1 -29 -10 -32Z" fill="#ad7a50" /><path d="M{-5+3*twist} -43 q-4 3 -2 7" fill="none" stroke="#d8aa77" stroke-width="2.2" /></g>
    <path d="M-2 -48 v-3 h5 v3 M-9 -32 q9 2 18 0" fill="#bdc7ba" />
  </g>
  {#each pinch as i (i)}
    {@const f = part(t,.065+i*.023,.25+i*.025)}
    {#if f>0 && f<1}<ellipse cx={mix(145+19*t,118+i*17%84,f)} cy={mix(64,85+i*7%20,f*f)} rx="1.35" ry=".95" fill="#3b332a" stroke="none" />{/if}
  {/each}
{/snippet}

{#snippet finish()}
  {@const pepper = part(p,0,.235)}
  {@const herbs = part(p,.225,.435)}
  {@const salt = part(p,.425,.615)}
  {@const frame = ease(p,.585,.728)}
  {@const scoop = ease(p,.70,.758)}
  {@const carry = ease(p,.76,.878)}
  {@const empty = ease(p,.878,.973)}
  {@const potX = 160-82*frame}
  {@const potY = 93+10*frame}
  {@const size = 1-.49*frame}
  {@const lifting = p>=.70}
  {@const x = mix(potX-8,216,carry)}
  {@const y = mix(potY-23*(1-scoop),102,carry)-26*Math.sin(carry*Math.PI)}
  <g transform="translate({potX} {potY}) scale({size}) translate(-160 -93)">
    {@render stew(.68,1,1,0,lifting)}
    {@render seasonSpecks(Math.floor(28*pepper),'#3c332a',1.45)}
    <g transform="translate(8 2)">{@render seasonSpecks(Math.floor(25*herbs),'#828a4b',2.2)}</g>
    <g transform="translate(156 78) scale(.75)">{@render steam(p,.62)}</g>
    {#if p<.25}<g opacity={1-ease(p,.215,.25)}>{@render pepperMill(pepper)}</g>{/if}
    {#if p>=.225 && herbs<1}{@render saltOrHerbs(herbs,158,true)}{/if}
    {#if p>=.425 && salt<1}{@render saltOrHerbs(salt,163,false,true)}{/if}
  </g>
  {#if frame>0}
    {@const bx = 370-149*frame}
    <g transform="translate({bx} 137) scale(.96)">{@render bowl()}
      {#if empty>0}
        <ellipse rx={63*Math.sqrt(empty)} ry={13.5*Math.sqrt(empty)} fill="#925435" stroke="none" />
        <g transform="scale({.69*Math.sqrt(empty)} {.62*Math.sqrt(empty)}) translate(-160 -94)">
          {@render seasonSpecks(19,'#45382e',2.1)}
          <g transform="translate(4 -1)">{@render seasonSpecks(24,'#8e9555',2.9)}</g>
        </g>
      {/if}
    </g>
  {/if}
  {#if p>.67}
    {@const tilt = 54*empty}
    <g opacity={ease(p,.67,.7)-ease(p,.974,1)}>
      {@render stream(x+11*Math.cos(tilt*Math.PI/180),y+11*Math.sin(tilt*Math.PI/180),221,137,'#925435',6,Math.sin(empty*Math.PI))}
      <g transform="translate({x} {y}) rotate({tilt}) translate(11 1)">
        <KitchenLadle full={scoop*(1-empty)} liquid="#925435" />
      </g>
    </g>
  {/if}
  {#if lifting}
    {#each [[125,96,-7,-3,203,136],[164,92,6,-3,236,133],[111,96,0,2,218,141]] as item,i (item)}
      {@const fall = ease(empty,.10+i*.09,.79+i*.09)}
      {@const tx = mix(mix(potX+size*(item[0]-160),x+item[2],scoop),item[4],fall)}
      {@const ty = mix(mix(potY+size*(item[1]-93),y+item[3],scoop),item[5],fall*fall)}
      <g transform="translate({tx} {ty}) rotate({i===2 ? 28 : i*11}) scale({mix(i===2 ? .7*size : .98*size,i===2 ? .79 : .90,fall)} {mix(i===2 ? .66*size : .83*size,i===2 ? .65 : .69,fall)})">
        {#if i===2}{@render coin()}{:else}{@render cube(1,.52)}{/if}
      </g>
    {/each}
  {/if}
{/snippet}

<g stroke="#49392f" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  {#if step>=1 && step<=7}<Prep {step} progress={p} />
  {:else if step>=8 && step<=15}<Pan {step} progress={p} />
  {:else if step===16}{@render addWater()}
  {:else if step===17}{@render addSpices()}
  {:else if step===18}{@render simmer()}
  {:else if step===19}{@render thicken()}
  {:else if step===20}{@render finish()}
  {/if}
</g>
