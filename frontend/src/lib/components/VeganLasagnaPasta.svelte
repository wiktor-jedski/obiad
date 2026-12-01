<svelte:options namespace="svg" />
<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { spinach } from './ChickenGratinFood.svelte';
  import { colander, basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { pourWater, sites } from './MejadraKitchen.svelte';
  import { bubbles } from './OssobucoFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { bowl, ease, part, mix, sieve } from './ZucchiniKitchen.svelte';
  import { sheets, sheet, spinachWater } from './VeganLasagnaFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const leaves=sites(15);
  const waterIn=$derived(part(p,0,.32));
  const potX=126, potY=119, radius=69;
  const wetX=(i:number)=>potX+((i*3)%10-4.5)*5.8;
  const wetY=(i:number)=>potY+((i*7)%10-4.5)*1.48;
  const wetAngle=(i:number)=>(i%4-1.5)*5;
  function scoop(batch:number){
    const t=part(p,.44+.255*batch,.695+.255*batch);
    const dip=ease(t,0,.19), up=ease(t,.20,.36), cross=ease(t,.34,.69), release=ease(t,.69,.79), withdraw=ease(t,.80,1);
    return {t,dip,up,cross,release,withdraw,x:mix(106+batch*37,252,cross)+withdraw*7,y:mix(119-20*(1-dip)-24*up,99,cross)-20*Math.sin(Math.PI*cross)-withdraw*24};
  }
</script>

{#snippet pot(pigment:number,level:number)}
  <g transform="translate({potX} {potY}) scale(1.13) translate(-160 -112)"><SoupVessel fill="#81918a"/></g>
  {#if level>0}
    <ellipse cx={potX} cy={potY+3*(1-level)} rx={radius*(.75+.245*level)} ry={17.4*(.76+.24*level)} fill="#aacbc7" stroke="none"/>
    <ellipse cx={potX} cy={potY+3*(1-level)} rx={radius*(.75+.245*level)} ry={17.4*(.76+.24*level)} fill={spinachWater} opacity={pigment} stroke="none"/>
  {/if}
{/snippet}

{#snippet rack()}
  <g transform="translate(251 123) scale(.63 .68)">{@render bowl()}</g>
  <g transform="translate(251 102) scale(-.64 .69)">{@render sieve()}</g>
{/snippet}

{#snippet blanch()}
  {@const feed=part(p,0,.36)}
  {@const wilt=ease(p,.23,.47)}
  {@render burner(potX,181,.83)}{@render pot(wilt,.48)}{@render rack()}
  {#if feed<1}<g transform={tipPose(feed,126,64,43,71)} opacity={1-ease(feed,.84,1)}>{@render bowl()}</g>{/if}
  {@render bubbles(p,potX,potY,56,12,.9)}
  {#each [0,1] as b (b)}
    {@const s=scoop(b)}
    {#if s.t>0 && s.t<1}<g transform="translate({s.x} {s.y}) rotate({-18+17*s.release}) scale(.94)" opacity={ease(s.t,0,.09)*(1-s.withdraw)}>{@render slotted()}</g>{/if}
    {#each leaves as l (l.i)}
      {#if l.i%2===b}
        {@const gather=ease(s.t,.06,.22)}
        {@const x=mix(106+b*37+l.x*27,mix(s.x+l.x*17,251+l.x*28+(b?6:-6),s.release),gather)}
        {@const y=mix(potY+l.y*8,mix(s.y-3+l.y*5,101+l.y*5,s.release),gather)}
        <g transform={feedPose(feed,126,64,43,l.x,l.y,l.i/14,x,y)}><g transform="rotate({l.angle}) scale({.79-.09*s.up})">{@render spinach(wilt)}</g></g>
      {/if}
    {/each}
    {#if s.up>0 && s.release<1}
      {#each [-9,7] as dx,j (dx)}
        {@const f=(s.t*4+j*.48)%1}
        <path d="M{s.x+dx} {s.y+9+12*f}v{2+2*f}" fill="none" stroke="#9abfb8" stroke-width="2" opacity={s.up*(1-f)}/>
      {/each}
    {/if}
  {/each}
  <g transform="translate(119 102)">{@render steam(p,.65)}</g>
{/snippet}

{#snippet boilSheets()}
  {@const parked=ease(p,.01,.19)}
  {@const boil=ease(p,.25,.41)}
  {@render burner(potX,181,.71+.24*boil)}{@render pot(1,.48+.52*ease(waterIn,.19,.76))}
  {#if parked<1}<g transform="translate({9*parked} 0)" opacity={1-parked}>
    {@render rack()}{#each leaves as l (l.i)}<g transform="translate({251+l.x*28+(l.i%2?6:-6)} {101+l.y*5}) rotate({l.angle}) scale(.70)">{@render spinach(1)}</g>{/each}
  </g>{/if}
  {#if waterIn<1}<g opacity={1-ease(waterIn,.78,.9)}>{@render pourWater(waterIn,113,119,.75)}</g>{/if}
  {@const tilt=ease(p,.34,.45)-ease(p,.86,.96)}
  {@const angle=-27*tilt}
  {@const cos=Math.cos(angle*Math.PI/180)}
  {@const sin=Math.sin(angle*Math.PI/180)}
  {@const x=247-25*tilt}
  {@const y=72+3*tilt}
  <g transform="translate({x} {y}) rotate({angle}) scale(.81 .71)" opacity={1-ease(p,.85,.96)}>{@render plate()}</g>
  {#each sheets as i (i)}
    {@const slide=ease(p,.405+i*.034,.485+i*.034)}
    {@const fall=ease(p,.455+i*.034,.55+i*.034)}
    {@const soft=ease(p,.55+i*.034,.68+i*.034)}
    {@const dx=(i%2)*2-46*slide}
    {@const dy=-2-(9-i)*2.1}
    <g transform="translate({mix(x+dx*cos-dy*sin,wetX(i),fall)} {mix(y+dx*sin+dy*cos,wetY(i),fall*fall)}) rotate({mix(angle-9+i%3*3,wetAngle(i),fall)}) scale({mix(.93,.88,fall)} {mix(.79,.62,fall)})">{@render sheet(soft)}</g>
  {/each}
  {@render bubbles(p,potX,potY,64,14,.32+.61*boil)}
  <g transform="translate(117 99)">{@render steam(p,.28+.56*boil)}</g>
{/snippet}

{#snippet drain()}
  {@const lift=ease(p,.02,.23)}
  {@const tip=ease(p,.19,.34)-ease(p,.57,.70)}
  {@const shrink=1-.28*lift}
  {@const off=ease(p,.60,.73)}
  {@const lipX=mix(potX+radius,133,lift)-5*off}
  {@const lipY=mix(potY,80,lift)-9*off}
  {@const turn=32*tip*Math.PI/180}
  {@const water=1-ease(p,.28,.59)}
  {@const stream=ease(p,.24,.31)-ease(p,.54,.61)}
  {@const drain=ease(p,.54,.68)-ease(p,.71,.83)}
  {@const move=ease(p,.67,.80)}
  {@const pourOut=ease(p,.76,.83)-ease(p,.93,.985)}
  {@const settle=ease(p,.938,1)}
  {@const cx=122+60*(move-settle)}
  {@const cy=130-24*(move-settle)}
  {@const ca=pourOut*30*Math.PI/180}
  <g opacity={lift} transform="translate(-6 {8*(1-lift)}) scale(.65 1)">{@render basin()}</g>
  <g opacity={1-lift}>{@render burner(potX,181,.7*(1-lift))}</g>
  {#if move>0}<g transform="translate({mix(257,247,move)} 159) scale(.91 .70)" opacity={move}>{@render plate()}</g>{/if}
  {#if off<1}<g transform="translate({lipX} {lipY}) rotate({32*tip}) scale({shrink}) translate({-potX-radius} {-potY})" opacity={1-off}>
    <g transform="translate({potX} {potY}) scale(1.13) translate(-160 -112)"><SoupVessel fill="#81918a"/></g>
    {#if water>0}<ellipse cx={potX+radius*(1-water)} cy={potY} rx={radius*.995*water} ry={17.4*Math.sqrt(water)} fill={spinachWater} stroke="none"/>{/if}
  </g>{/if}
  {#if stream>0}<path d="M{lipX} {lipY} Q{lipX+4} {lipY+6} 133 129" fill="none" stroke="#99c3b4" stroke-width={6*stream}/>{/if}
  <g transform="translate({cx} {cy}) rotate({30*pourOut}) scale(.90 .78)" opacity={lift}>{@render colander()}</g>
  {#if stream+drain>0}<g fill="none" stroke="#8ab5ba" stroke-width="2" opacity={stream+.8*drain}>
    {#each [-27,-9,11,26] as dx,j (dx)}{@const q=(p*8+j*.26)%1}<path d="M{cx+dx} {cy+26+11*q}v{3+3*q}"/>{/each}
  </g>{/if}
  {#each sheets as i (i)}
    {@const slide=ease(p,.23+.017*i,.32+.017*i)}
    {@const fall=ease(p,.32+.017*i,.42+.017*i)}
    {@const dx=(wetX(i)-potX-radius)*(1-slide)*shrink}
    {@const dy=(wetY(i)-potY)*(1-slide)*shrink}
    {@const fromX=lipX+dx*Math.cos(turn)-dy*Math.sin(turn)}
    {@const fromY=lipY+dx*Math.sin(turn)+dy*Math.cos(turn)}
    {@const toPlate=ease(p,.80+.007*i,.87+.007*i)}
    {@const slip=ease(p,.775+.007*i,.80+.007*i)}
    {@const bx=mix(((i%4)-1.5)*7,46,slip)}
    {@const by=mix(2-i*.95,0,slip)}
    {@const x=mix(fromX,mix(cx+bx*Math.cos(ca)-by*Math.sin(ca),244+(i%3)*3,toPlate),fall)}
    {@const y=mix(fromY,mix(cy+bx*Math.sin(ca)+by*Math.cos(ca),159-i*1.65,toPlate*toPlate),fall*fall)}
    <g transform="translate({x} {y}) rotate({mix(wetAngle(i)+32*tip,mix(i%4*3-5+30*pourOut,-10+i*1.8,toPlate),fall)}) scale({mix(.88*shrink,mix(.88,1.04,toPlate),fall)} {mix(.62*shrink,mix(.7,.82,toPlate),fall)})">{@render sheet(1)}</g>
  {/each}
{/snippet}

{#if step===5}{@render blanch()}{:else if step===6}{@render boilSheets()}{:else if step===7}{@render drain()}{/if}
