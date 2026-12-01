<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import KitchenLadle from './KitchenLadle.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { hotPad } from './LambTagineFood.svelte';
  import { lid,stream } from './OssobucoFood.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { crushed } from './BeefBourguignonFood.svelte';
  import { plate,steam } from './PierogiFood.svelte';
  import { bowl,spoon,ease,mix,part } from './ZucchiniKitchen.svelte';
  import { garnish } from './PotatoSaladFood.svelte';
  import { base, gravy, meat, veg, leafBits, bayLeaf, casserole, dumpling, meats,vegSites,leaves,balls,specks,brown } from './BeefDumplingStewFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const layout=[[179,91],[270,91],[179,150],[270,150]];
  const finalLayout=[[90,85],[231,85],[90,151],[231,151]];
  const parsley=[[-17,-5,18],[6,-8,-24],[20,5,16],[-6,4,43],[14,-3,-5],[-13,1,-17],[1,-1,28]];
  const rawPlate=balls.map((_,i)=>[87+i%4*25,33+Math.floor(i/4)*11]);
  const pair=(i:number)=>Math.floor(i/2);
  const servingX=70,servingY=86,servingScale=.44;
  const sourceX=(x:number)=>servingX+servingScale*(x-160);
  const sourceY=(y:number)=>servingY+servingScale*(y-93);
  const potX=126,potY=113,potScale=.83;
  const benchX=(x:number)=>potX+potScale*(x-160);
  const benchY=(y:number)=>potY+potScale*(y-93);
</script>

{#snippet ovenPan(ballsIn:boolean,bake:number)}
  <g transform="translate(160 94) scale(.40) translate(-160 -93)">
    {@render casserole(!ballsIn,ballsIn,bake)}
    {#if !ballsIn}<g transform="translate(160 93)">{@render lid()}</g>{/if}
  </g>
{/snippet}
{#snippet beforeBraise()}
  {@render base(.96,1)}{@render gravy(1,1)}
  {#each meats as b,i (b)}<g transform="translate({b[0]} {b[1]})">{@render meat(i,1,0,1)}</g>{/each}
  {#each vegSites as v,i (v)}<g transform="translate({v[0]} {v[1]})">{@render veg(i,.4)}</g>{/each}
  {#each specks as s (s.i)}<g transform="translate({160+84*s.x} {94+18*s.y}) rotate({s.angle}) scale(.79)">{@render leafBits(s.i)}</g>{/each}
  {#each leaves as l,i (l)}<g transform="translate({l[0]} {l[1]})">{@render bayLeaf(i)}</g>{/each}
{/snippet}
{#snippet braise()}
  {@const cover=ease(p,.035,.23)}
  {@const room=ease(p,.23,.38)}
  {@const load=ease(p,.31,.52)}
  {@const close=ease(p,.54,.64)}
  {@const minutes=Math.round(120*(1-ease(p,.64,.85)))}
  {@const check=ease(p,.849,.92)}
  {#if room<1}<g transform="translate(24 34) scale(.85)" opacity={1-room}>{@render burner(160,180,.82*(1-room))}</g>{/if}
  {#if room>0}<g opacity={room}>
    <KitchenOven heat={1} setting="180°C" timing={'~'+Math.floor(minutes/60)+':'+String(minutes%60).padStart(2,'0')+' h'} door={1-close}>
      {#if load===1}{@render ovenPan(false,0)}{/if}
    </KitchenOven>
  </g>{/if}
  {#if load<1}<g transform="translate(160 {mix(113,94,load)-9*Math.sin(load*Math.PI)}) scale({mix(.85,.40,load)}) translate(-160 -93)">
    {@render beforeBraise()}
    <g transform="translate({160+38*(1-cover)} {93-33*(1-cover)}) rotate({-10*(1-cover)})" opacity={ease(p,0,.065)}>{@render lid()}</g>
  </g>{/if}
  {#if check>0}<g opacity={check}>
    <path d="M174 109L204 125" stroke="#d7b889" stroke-width="2.3"/>
    <ellipse cx="229" cy="144" rx="41" ry="31" fill="#98603e" stroke="#e5c597" stroke-width="2.8"/>
    <path d="M199 143q8 -5 16 -4m19 22q9 -1 16 -6" stroke="#c38856" fill="none"/>
    <g transform="translate(226 146) scale(2.33 1.99)">{@render meat(9,1,0,.70)}</g>
    <g transform="translate(226 142) translate(-171 -134)">{@render thermometer(.68+.24*part(p,.875,.98),'63°C')}</g>
  </g>{/if}
{/snippet}

{#snippet removeLeaves()}
  {@const open=ease(p,.02,.14)}
  {@const pull=ease(p,.15,.37)}
  {@const uncover=ease(p,.39,.57)}
  {@const time=2*part(p,.575,.97)}
  {@const n=Math.min(1,Math.floor(time))}
  {@const f=time-n}
  {@const carry=ease(f,.23,.70)}
  {@const settle=ease(f,.70,.81)}
  {@const reset=ease(f,.82,1)}
  {@const dx=249+n*17}
  {@const dy=145+n*2}
  {@const sx=mix(benchX(leaves[n][0]),dx,carry)}
  {@const sy=mix(benchY(leaves[n][1]),dy-4,carry)-37*Math.sin(carry*Math.PI)}
  {#if pull<1}<g opacity={1-pull} transform="translate({-65*pull} 0)"><KitchenOven heat={1} setting="180°C" timing="0:00 h" door={open}>{#if pull===0}{@render ovenPan(false,0)}{/if}</KitchenOven></g>{/if}
  {#if pull>0}
    <g opacity={pull} transform="translate({potX} 174) scale(.84)">{@render hotPad()}</g>
    <g transform="translate({mix(160,potX,pull)} {mix(94,potY,pull)+7*Math.sin(pull*Math.PI)}) scale({mix(.40,potScale,pull)}) translate(-160 -93)">
      {@render casserole(false)}
      {#if time===0}{#each leaves as l,i (l)}<g transform="translate({l[0]} {l[1]})">{@render bayLeaf(i)}</g>{/each}{/if}
      <g transform="translate(151 76) scale(.85)">{@render steam(p,.76*uncover)}</g>
      {#if uncover<1}<g transform="translate({160-37*uncover} {93-62*uncover}) rotate({-12*uncover})" opacity={1-ease(uncover,.68,1)}>{@render lid()}</g>{/if}
    </g>
    {#if uncover>0}<g transform="translate(258 147) scale(.55 .63)" opacity={uncover}>{@render plate()}</g>{/if}
    {#if time>0}
      {#each leaves as l,i (l)}
        <g transform="translate({i<n?249+i*17:i===n?sx:benchX(l[0])} {i<n?145+i*2:i===n?sy+4*settle:benchY(l[1])}) scale({potScale})">{@render bayLeaf(i)}</g>
      {/each}
      {#if time<2}<g transform="translate({mix(sx,benchX(leaves[1][0]),reset)} {mix(sy-15*(1-ease(f,0,.21)),benchY(leaves[1][1])-15,reset)}) rotate(-9) scale(.67)" opacity={Math.min(1,time*9)*(1-ease(time,1.83,2))}>{@render tongs(1-ease(f,.04,.22)+ease(f,.70,.83))}</g>{/if}
    {/if}
  {/if}
{/snippet}

{#snippet arrange()}
  {@const run=8*part(p,.035,.955)}
  {@const n=Math.min(7,Math.floor(run))}
  {@const f=run-n}
  {@const go=ease(f,.16,.68)}
  {@const put=ease(f,.68,.79)}
  {@const back=ease(f,.79,1)}
  {@const sx=mix(rawPlate[n][0],benchX(balls[n][0]),go)}
  {@const sy=mix(rawPlate[n][1],benchY(balls[n][1])-3,go)-14*Math.sin(Math.PI*go)}
  <g transform="translate({potX} 174) scale(.84)">{@render hotPad()}</g>
  <g transform="translate({potX} {potY}) scale({potScale}) translate(-160 -93)">{@render casserole(false)}<g transform="translate(208 75) scale(.66)">{@render steam(p,.50)}</g></g>
  {#if p<.99}<g transform="translate(125 40) scale(.85 .82)" opacity={1-ease(p,.94,.99)}>{@render plate()}</g>{/if}
  {#if run<8}<g transform="translate({mix(sx,rawPlate[Math.min(7,n+1)][0],back)} {mix(sy+3-12*(1-ease(f,.01,.14))-12*put,rawPlate[Math.min(7,n+1)][1]-9,back)}) rotate({38-13*put}) scale(.72)" opacity={ease(p,0,.04)-ease(p,.925,.96)}>{@render spoon()}</g>{/if}
  {#each balls as b,i (b)}
    {@const prev=i<n}
    <g transform="translate({prev?benchX(b[0]):i===n?sx:rawPlate[i][0]} {prev?benchY(b[1]):i===n?sy+3*put:rawPlate[i][1]}) scale({potScale})">{@render dumpling(i)}</g>
  {/each}
{/snippet}
{#snippet bake()}
  {@const reveal=ease(p,.035,.20)}
  {@const load=ease(p,.16,.37)}
  {@const close=ease(p,.39,.49)}
  {@const bake=ease(p,.49,.79)}
  {@const open=ease(p,.79,.88)}
  {@const pull=ease(p,.885,.985)}
  {#if reveal<1}<g opacity={1-reveal} transform="translate({potX} 174) scale(.84)">{@render hotPad()}</g>{/if}
  {#if reveal>0 && pull<1}<g opacity={reveal*(1-pull)}><KitchenOven heat={1} setting="180°C" timing={'~'+Math.round(20*(1-bake))+' min'} door={1-close+open}>{#if load===1 && pull===0}{@render ovenPan(true,bake)}{/if}</KitchenOven></g>{/if}
  {#if load<1 || pull>0}
    <g transform="translate({mix(potX,160,load)-34*pull} {mix(potY,94,load)+19*pull}) scale({mix(potScale,.4,load)+.43*pull}) translate(-160 -93)">
      {@render casserole(false,true,bake)}<g transform="translate(166 73)">{@render steam(p,.63*pull)}</g>
    </g>
  {/if}
{/snippet}

{#snippet serving(i:number,fill:number)}
  {@render plate()}
  <g transform="translate(-5 0) scale(1.20 .95)">{@render crushed(.45)}</g>
  {#if fill>0}
    <g transform="translate(7 1) scale({Math.sqrt(fill)})">
      <path d="M-30 6Q-37 1 -24 -2Q-22 -8 -9 -6Q2 -12 12 -8Q24 -10 28 -5Q40 -2 31 4Q20 9 6 8Q-15 13 -30 6Z" fill={brown} stroke="#77472f" stroke-width="1.3"/>
      <path d="M-18 6q9 3 19 1m16 -2 8 -2" fill="none" stroke="#c68c5c" stroke-width="1.4"/>
    </g>
    <g opacity={fill}><g transform="translate(-6 -.6) scale(.82)">{@render meat(2*i,1,0,.3)}</g><g transform="translate(15 5) scale(.88)">{@render veg(1,1)}</g><g transform="translate(28 0) scale(.73)">{@render veg(4,1)}</g></g>
  {/if}
{/snippet}
{#snippet ladleFour()}
  {@const run=4*part(p,.05,.97)}
  {@const n=Math.min(3,Math.floor(run))}
  {@const f=run-n}
  {@const gather=ease(f,.13,.26)}
  {@const carry=ease(f,.27,.61)}
  {@const tip=ease(f,.62,.73)}
  {@const pour=ease(f,.66,.82)}
  {@const reset=ease(f,.84,1)}
  {@const here=balls[n*2]}
  {@const next=balls[Math.min(6,(n+1)*2)]}
  {@const x=mix(mix(sourceX(here[0]),layout[n][0]+2,carry),sourceX(next[0]),reset)}
  {@const y=mix(mix(sourceY(here[1])-18*(1-ease(f,0,.13)),layout[n][1]-22,carry)-24*Math.sin(carry*Math.PI),sourceY(next[1])-18,reset)-15*Math.sin(reset*Math.PI)}
  <g transform="translate({servingX} {servingY}) scale({servingScale}) translate(-160 -93)">{@render casserole(false,false,1,n+gather)}</g>
  {#each layout as s,i (s)}
    <g transform="translate({s[0]} {s[1]}) scale(.66 .86)">{@render serving(i,i<n?1:i===n?pour:0)}</g>
  {/each}
  {#if run<4}
    {@render stream(x+4*tip,y+2,layout[n][0]+5,layout[n][1],brown,4.7,ease(f,.62,.68)-ease(f,.78,.85))}
    <g transform="translate({x} {y}) rotate({-48*tip*(1-reset)}) scale(.90) translate(11 1)" opacity={1-ease(run,3.83,4)}><KitchenLadle full={gather*(1-pour)} liquid={brown}/></g>
    {#if gather>0 && pour<1}<g transform="translate({x+3} {y-2}) scale(.40)" opacity={gather*(1-pour)}>{@render meat(n,1,0,.5)}</g>{/if}
  {/if}
  {#each balls as b,i (b)}
    {@const j=pair(i)}
    {@const slot=i%2}
    {@const targetX=layout[j][0]+(slot?13:-12)}
    {@const targetY=layout[j][1]+(slot?-4:-5)}
    {@const drop=j===n?ease(f,.65+.035*slot,.78+.035*slot):0}
    {@const settled=j<n}
    {@const gx=j===n?mix(sourceX(b[0]),x+(slot?5:-5),gather):sourceX(b[0])}
    {@const gy=j===n?mix(sourceY(b[1]),y-3,gather):sourceY(b[1])}
    <g transform="translate({settled?targetX:mix(gx,targetX,drop)} {settled?targetY:mix(gy,targetY,drop*drop)}) scale({settled?.64:mix(servingScale,.64,drop)})">{@render dumpling(i,1,1)}</g>
  {/each}
{/snippet}
{#snippet garnishFour()}
  {@const room=ease(p,.085,.19)}
  {@const run=4*part(p,.19,.96)}
  {@const n=Math.min(3,Math.floor(run))}
  {@const f=run-n}
  {@const travel=ease(f,.78,1)}
  {@const next=Math.min(3,n+1)}
  {@const cx=mix(finalLayout[n][0],finalLayout[next][0],travel)}
  {@const cy=mix(finalLayout[n][1]-35,finalLayout[next][1]-35,travel)-12*Math.sin(travel*Math.PI)}
  {@const tilt=ease(f,.02,.23)-ease(f,.70,.82)}
  {#if p<.085}<g opacity={1-ease(p,.01,.085)} transform="translate({servingX} {servingY}) scale({servingScale}) translate(-160 -93)">{@render casserole(false,false,1,4)}</g>{/if}
  {#each layout as s,i (s)}
    {@const px=mix(s[0],finalLayout[i][0],room)}
    {@const py=mix(s[1],finalLayout[i][1],room)}
    <g transform="translate({px} {py}) scale({.66+.23*room} {.86+.12*room})">{@render serving(i,1)}</g>
    {#each [0,1] as slot (slot)}<g transform="translate({px+(slot?13:-12)*(1+.25*room)} {py-5}) scale({.64+.16*room})">{@render dumpling(2*i+slot,1,1)}</g>{/each}
  {/each}
  {#if p>=.16 && run<4}<g transform="translate({cx} {cy}) rotate({37*tilt}) translate(-24 0) scale(.34)" opacity={ease(p,.16,.19)*(1-ease(run,3.78,4))}>{@render bowl()}</g>{/if}
  {#each finalLayout as s,j (s)}
    {#each parsley as leaf,i (leaf)}
      {@const fall=j<n?1:j===n?part(f,.21+.045*i,.38+.045*i):0}
      {@const storedX=cx+(-24+leaf[0]*.39)*Math.cos(.645*tilt)}
      {@const storedY=cy+(-24+leaf[0]*.39)*Math.sin(.645*tilt)+leaf[1]*.19}
      {#if p>=.16}<g transform="translate({mix(storedX,s[0]+leaf[0],fall)} {mix(storedY,s[1]+leaf[1]-5,fall*fall)}) rotate({leaf[2]+42*Math.sin(fall*Math.PI)}) scale({.43+.19*fall})" opacity={ease(p,.16,.19)}>{@render garnish(1)}</g>{/if}
    {/each}
  {/each}
{/snippet}

{#if step===14}{@render braise()}{:else if step===18}{@render removeLeaves()}{:else if step===19}{@render arrange()}{:else if step===20}{@render bake()}{:else if step===21}{@render ladleFour()}{:else if step===22}{@render garnishFour()}{/if}
