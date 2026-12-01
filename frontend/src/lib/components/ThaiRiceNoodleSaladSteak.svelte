<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Skillet from './Skillet.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { oil } from './RiceWithMincedMeatAndBroccoliFood.svelte';
  import { board, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { timer } from './PadThai.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { brushHead } from './StuffedPeppers.svelte';
  import { sesame } from './SesameCucumberSaladFood.svelte';
  import { spatula } from './ZucchiniFrying.svelte';
  import { panSites } from './SteakDianeFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { edges,sirloin,sliceDefs,steakSlice } from './ThaiRiceNoodleSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const scatter=sites(80);
  const onBoard=[[115,99],[230,99],[115,144],[230,144]];
  const onTray=[[49,92],[110,92],[49,131],[110,131]];
  const upper=[[79,48],[129,48],[76,68],[126,68]];
  const rested=[[197,79],[258,79],[197,109],[258,109]];
  const pi=Math.PI;
</script>

{#snippet steelTongs(x:number,y:number,open:number,size:number)}<g transform="translate({x} {y}) scale({size})">{@render tongs(open)}</g>{/snippet}
{#snippet rawTray()}
  <path d="M50 76H264q7 0 9 7l21 74q2 11 -10 12H38q-12 -1 -10 -12l16 -74q1 -7 6 -7Z" fill="#bb7973" stroke="#754c49"/>
  <path d="M54 82h207q4 0 5 5l19 66q1 7 -6 7H43q-7 0 -6 -6l13 -66q1 -6 4 -6Z" fill="#e1ae9e" stroke="#a26760"/>
{/snippet}
{#snippet seedPlate()}
  {@const load=2*part(p,.035,.56)}
  {@const spread=part(p,.57,.94)}
  {@const sweep=(1-Math.cos(4*pi*spread))/2}
  <g transform="translate(161 128) scale(1.43 1.53)">{@render plate()}</g>
  {#each scatter as s (s.i)}
    {@const h=s.i%2}
    {@const f=load-h}
    {@const x=142+35*h}
    {@const drop=part(f,.20+.26*(s.i/80),.48+.26*(s.i/80))}
    {@const level=ease(spread,.01+.34*(1-s.x)/2,.40+.49*(1-s.x)/2)}
    {#if drop>0}<g transform="translate({mix(x+s.x*5,mix(x+s.x*16,161+s.x*85,level),drop)} {mix(71+s.y*3,125+s.y*(4+14*level),drop*drop)}) rotate({s.angle+85*s.y+30*level})">{@render sesame(s.i)}</g>{/if}
  {/each}
  {#if load<2}
    {@const f=load-Math.floor(load)}
    <g transform="translate({142+Math.floor(load)*35+24*ease(f,.77,1)} {73-13*ease(f,.77,1)}) rotate({-43*ease(f,.12,.32)}) scale(.83)" opacity={1-ease(f,.77,1)}>{@render spoon()}</g>
    {#each scatter as s (s.i)}{#if s.i%2===Math.floor(load) && f<.20+.26*s.i/80}<g transform="translate({142+Math.floor(load)*35+s.x*5} {71+s.y*3}) rotate({s.angle}) scale(.79)">{@render sesame(s.i)}</g>{/if}{/each}
  {:else if spread>0 && spread<1}
    {@const touch=ease(spread,0,.12)-ease(spread,.87,1)}
    <g transform="translate({217-117*sweep} {124+7*Math.sin(spread*4*pi)-20*(1-touch)}) rotate(13) scale(.87)" opacity={touch}>{@render spoon()}</g>
  {/if}
{/snippet}

{#snippet oiling()}
  {@const pours=4*part(p,.025,.32)}
  {@const rubbing=4*part(p,.33,.96)}
  {@const j=Math.min(3,Math.floor(pours))}
  {@const k=Math.min(3,Math.floor(rubbing))}
  {@const f=rubbing-k}
  {@render rawTray()}
  {#each onBoard as xy,i (xy)}
    {@const drop=part(pours-i,.21,.53)}
    {@const wet=ease(rubbing-i,.15,.82)}
    <g transform="translate({xy[0]} {xy[1]}) scale(1.09 .87)">{@render sirloin(0,0,wet)}
      {#if drop>0 && wet<1}<ellipse cx="-7" cy={-37*(1-drop*drop)} rx={mix(2,5,drop)*(1-wet)} ry={mix(3.1,2.4,drop)*(1-wet)} fill="#d5b064" stroke="#b08f4e" stroke-width=".9"/>{/if}
    </g>
  {/each}
  {#if pours<4}
    {@const f=pours-j}
    {@const advance=ease(f,.64,1)}
    <g transform="translate({mix(onBoard[j][0],onBoard[Math.min(3,j+1)][0],advance)-6} {mix(onBoard[j][1],onBoard[Math.min(3,j+1)][1],advance)-32-6*Math.sin(advance*pi)}) rotate({-35*(ease(f,.06,.22)-ease(f,.52,.70))}) scale(.63)" opacity={1-ease(pours,3.8,4)}>{@render spoon()}<ellipse rx={10*(1-pours/4)} ry={4*(1-pours/4)} transform="rotate(-20)" fill="#d6b660" stroke="none"/></g>
  {/if}
  {#if rubbing>0 && rubbing<4}
    {@const brush=part(f,.12,.82)}
    {@const touch=ease(f,0,.12)-ease(f,.83,.97)}
    {@const travel=ease(f,.83,1)}
    {@const x=mix(onBoard[k][0],onBoard[Math.min(3,k+1)][0],travel)-17+33*Math.sin(pi*brush*1.5)**2}
    <g transform="translate({x} {mix(onBoard[k][1],onBoard[Math.min(3,k+1)][1],travel)-5+5*Math.sin(brush*2*pi)-22*(1-touch)}) rotate({18+14*Math.sin(brush*2*pi)}) scale(.72)" opacity={ease(rubbing,0,.09)-ease(rubbing,3.90,4)}>{@render brushHead()}</g>
  {/if}
{/snippet}

{#snippet coating()}
  {@const time=4*part(p,.02,.97)}
  <g transform="translate(80 112) scale(.50 .73) translate(-159 -120)">{@render rawTray()}</g>
  <g transform="translate(225 114) scale(.96 1.23)">{@render plate()}</g>
  {#each scatter as s (s.i)}
    {@const quadrant=Number(s.x>0)+2*Number(s.y>0)}
    {@const pickup=ease(time,quadrant+.37+(s.i%2)*.21,quadrant+.44+(s.i%2)*.21)}
    {#if pickup<1}<g transform="translate({225+s.x*48} {113+s.y*14}) rotate({s.angle+85*s.y})" opacity={1-pickup}>{@render sesame(s.i)}</g>{/if}
  {/each}
  {#each onTray as xy,i (xy)}
    {@const f=part(time-i)}
    {@const move=ease(f,.06,.29)-ease(f,.72,.95)}
    {@const roll=ease(f,.41,.58)}
    {@const lift=Math.sin(pi*move)}
    {@const press=.14*(ease(f,.30,.36)-ease(f,.39,.43)+ease(f,.58,.64)-ease(f,.67,.72))}
    {@const x=mix(xy[0],225+(i%2-.5)*34,move)}
    {@const y=mix(xy[1],113+(Math.floor(i/2)-.5)*9,move)-29*lift-13*Math.sin(pi*roll)}
    <g transform="translate({x} {y}) rotate({-6+8*lift}) scale({.73+.38*move} {(.65+.25*move)*(1-.83*Math.sin(pi*roll))-press})">{@render sirloin(0,ease(roll,.39,.75),1-move*.8)}</g>
    {#if f>0 && f<1}<g opacity={ease(f,0,.07)-ease(f,.94,1)}>{@render steelTongs(x+6,y-2,1-(ease(f,.01,.09)-ease(f,.91,.98)),.67)}</g>{/if}
  {/each}
{/snippet}

{#snippet frying()}
  {@const load=4*part(p,.015,.25)}
  {@const elapsed=part(p,.24,.77)}
  {@const turning=4*part(p,.43,.58)}
  {@const check=4*part(p,.77,.98)}
  {@render burner(146,169,.85)}<Skillet/>{@render oil(.57,1,p)}
  {#if load<4}<g transform="translate(103 59) scale(.43 .46) translate(-159 -120)" opacity={1-ease(load,3.80,4)}>{@render rawTray()}</g>{/if}
  {#each panSites as xy,i (xy)}
    {@const move=ease(load-i,.10,.80)}
    {@const flip=ease(turning-i,.21,.74)}
    {@const arch=Math.sin(flip*pi)}
    {@const x=mix(upper[i][0],xy[0],move)}
    {@const y=mix(upper[i][1],xy[1],move)-15*Math.sin(move*pi)-18*arch}
    {@const brown=.14*ease(elapsed,.03,.35)+.63*ease(flip,.46,.58)+.23*ease(elapsed,.66,1)}
    <g transform="translate({x} {y}) rotate({xy[2]+9*arch}) scale({mix(.62,.85,move)} {mix(.53,.69,move)*(1-.86*arch)})">{@render sirloin(brown,1)}</g>
    {#if load-i>0 && load-i<1}<g opacity={ease(load-i,0,.08)-ease(load-i,.82,.99)}>{@render steelTongs(x+6,y,1-ease(load-i,.02,.12)+ease(load-i,.80,.97),.55)}</g>
    {:else if turning-i>0 && turning-i<1}<g opacity={ease(turning-i,0,.17)-ease(turning-i,.82,.99)}>{@render steelTongs(x+6,y,1-ease(turning-i,.03,.19)+ease(turning-i,.76,.93),.62)}</g>{/if}
  {/each}
  {#if elapsed>0}<g opacity={ease(elapsed,0,.16)}>{@render timer('≈5 min',elapsed)}</g><g opacity={.62*ease(elapsed,0,.28)}>{@render steam(141,88,p)}</g>{/if}
  {#if check>0}
    {@const i=Math.min(3,Math.floor(check))}
    {@const local=check-i}
    {@const probe=i===3?part(local,0,.52):part(local,0,.50)*(1-ease(local,.77,.98))}
    <g transform="translate({panSites[i][0]-171} {panSites[i][1]-134})">{@render thermometer(.67+.33*probe,'63°C')}</g>
  {/if}
{/snippet}

{#snippet resting()}
  {@const time=4*part(p,.02,.56)}
  {@const focus=ease(p,.58,.78)}
  <g transform="translate({96-205*focus} 138) scale(.61) translate(-146 -120)">{@render burner(146,169,0)}<Skillet/>{@render oil(.57,0,p)}</g>
  <g transform="translate({mix(228,159,focus)} {mix(93,120,focus)}) scale({mix(.51,1,focus)} {mix(.66,1,focus)}) translate(-159 -120)">{@render board()}</g>
  {#each panSites as xy,i (xy)}
    {@const f=part(time-i)}
    {@const move=ease(f,.13,.82)}
    {@const x=mix(96+.61*(xy[0]-146),mix(rested[i][0],onBoard[i][0],focus),move)}
    {@const y=mix(138+.61*(xy[1]-120),mix(rested[i][1],onBoard[i][1],focus),move)-28*Math.sin(move*pi)}
    {#if f>0 && f<1}<g transform="translate({x+6+13*(1-ease(f,0,.13))+14*ease(f,.82,1)} {y+4}) scale(.58)" opacity={ease(f,0,.10)-ease(f,.82,1)}>{@render spatula()}</g>{/if}
    <g transform="translate({x} {y}) rotate({xy[2]*(1-move)}) scale({mix(.52,.63,move)+.40*focus} {mix(.43,.58,move)+.26*focus})">{@render sirloin(1,1)}</g>
  {/each}
  {#if time>3.7}<g opacity={ease(time,3.7,4)}>{@render timer('5 min',part(p,.57,.98))}</g>{/if}
{/snippet}

{#snippet slicing()}
  {@const cuts=edges.length-2}
  {@const time=onBoard.length*cuts*part(p,.025,.96)}
  {@const k=Math.min(onBoard.length*cuts-1,Math.floor(time))}
  {@const f=time-k}
  {@render board()}{@render sliceDefs(id)}
  {#each onBoard as xy,i (xy)}
    {@const start=cuts*i}
    <g transform="translate({xy[0]} {xy[1]}) scale(1.03 .84)">
      {#each edges.slice(1) as edge,j (edge)}
        {@const contact=start+Math.min(cuts-1,j)+.63}
        {@const released=ease(time,contact,contact+.18)}
        <g transform="translate({(j-cuts)*4.5*released} {((j%3)-1)*1.5*released})">{@render steakSlice(id,j,released)}</g>
      {/each}
    </g>
  {/each}
  {#if p<.995}
    {@const next=Math.min(k+1,onBoard.length*cuts-1)}
    {@const site=onBoard[Math.floor(k/cuts)]}
    {@const nextSite=onBoard[Math.floor(next/cuts)]}
    {@const cross=ease(f,.80,1)}
    {@const down=part(f,.08,.63)-ease(f,.67,.80)}
    {@const x=mix(site[0]+edges[1+k%cuts]*1.03,nextSite[0]+edges[1+next%cuts]*1.03,cross)}
    {@const y=mix(site[1],nextSite[1],cross)-24+38*down}
    <g opacity={1-ease(p,.96,.995)}><ChefKnife transform="translate({x} {y}) rotate(-103) scale(.44) translate(48 22)"/></g>
  {/if}
{/snippet}

{#if step===16}{@render seedPlate()}{:else if step===17}{@render oiling()}{:else if step===18}{@render coating()}{:else if step===19}{@render frying()}{:else if step===20}{@render resting()}{:else if step===21}{@render slicing()}{/if}
