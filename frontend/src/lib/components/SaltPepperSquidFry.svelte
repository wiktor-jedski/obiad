<svelte:options namespace="svg" />
<script lang="ts">
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { oilPot } from './ChickenKaraageFood.svelte';
  import { oilBottle, thermometer } from './ChickenCouscousTools.svelte';
  import { breadCube } from './TiroleanDumplingsFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { dip, flour, garnish, pieces, salt, saltDish, strip, tray } from './SaltPepperSquidFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const batches=[0,1], slots=[0,1,2], foam=sites(15), saltSites=sites(15), toppers=sites(18);
  const prepX=(i:number)=>(i%3-1)*49+(i<3?-5:5);
  const trayX=(i:number)=>(i%3-1)*57+(i<3?-2:2);
  const trayY=(i:number)=>i<3?-16:13;
  const platterX=(i:number)=>130+(i%3-1)*52+(i<3?-7:6);
  const platterY=(i:number)=>133+(i<3?-13:9)+(i%3===1?-2:1);
  const bathX=(j:number)=>(j-1)*39;
  const bathY=(j:number)=>j===1?4:-2;
  const batchTime=(b:number)=>part(p,b?.55:.14,b?.985:.55);
</script>

{#snippet hob(x:number,y:number,k:number,level=1,heat=1)}
  <g transform="translate({x} {y}) scale({k}) translate(-160 -100)">{@render oilPot(id,level,heat,p)}</g>
{/snippet}
{#snippet fizz(x:number,y:number,energy:number,k=1)}
  {#if energy>0}<g transform="translate({x} {y}) scale({k})" opacity={energy} fill="#fff2bd" fill-opacity=".35" stroke="#fff1b9" stroke-width="1.1">
    {#each foam as q (q.i)}
      {@const f=(p*13+.323*q.i)%1}
      <ellipse cx={22*q.x} cy={8*q.y-2.4*f} rx={.75+1.5*f} ry={.5+.85*f} opacity={Math.sin(Math.PI*f)}/>
    {/each}
  </g>{/if}
{/snippet}
{#snippet utensil(x:number,y:number,k:number,opacity:number,angle=0)}
  {#if opacity>0}<g transform="translate({x} {y}) rotate({angle}) scale({k})" opacity={opacity}>{@render slotted()}</g>{/if}
{/snippet}
{#snippet drips(x:number,y:number,t:number)}
  {#each [-7,1,9] as dx,j (dx)}
    {@const f=part(t,.08+j*.18,.41+j*.18)}
    {#if f>0 && f<1}<path d="M0 -2.6Q-3.1 1.8 -.5 3.2Q2.7 4 1.8 .8Z" transform="translate({x+dx} {y+4+22*f*f})" opacity={1-f} stroke="none" fill="#d5ac55"/>{/if}
  {/each}
{/snippet}
{#snippet heating()}
  {@const t=.31*part(p,.012,.34)}
  {@const level=ease(t,.06,.20)}
  {@const heat=ease(p,.29,.49)}
  {@const check=ease(p,.35,.47)}
  {@const retreat=ease(p,.54,.625)}
  {@const temp=Math.round(mix(31,180,ease(p,.405,.54)))}
  {@const lower=ease(p,.61,.695)}
  {@const toast=ease(p,.705,.865)}
  {@const lift=ease(p,.87,.94)}
  {@const bx=132-9*(1-lower)+9*lift}
  {@const by=98-40*(1-lower)-22*lift}
  {@render hob(158,100,1,level,heat)}
  <g transform="translate(0 -20)">{@render oilBottle(t)}</g>
  <!-- The cutaway in the side of the pan compares the oil depth with its full height. -->
  <g transform="translate(157 143)" opacity={level}>
    <path d="M-34 -21H34L32 18Q0 23 -32 18Z" fill="#736759" stroke="#8d563d" stroke-width="1.6"/>
    <path d="M-32 {18-12*level}Q0 {21-12*level} 32 {18-12*level}L31 17Q0 22 -31 17Z" fill="#e2b655" stroke="none"/>
    <path d="M-25 6v11m-2 -11h5m-5 11h5" fill="none" stroke="#fff4cb" stroke-width="1.3"/>
    <text x="3" y="4" text-anchor="middle" stroke="none" fill="#fff2ca" font-weight="bold" font-size="12" font-family="system-ui,sans-serif">7 cm</text>
  </g>
  {#if check>0 && retreat<1}<g transform="translate({-8+20*retreat} {-35-19*retreat})" opacity={1-retreat}>{@render thermometer(.68+.22*check,`${temp}°C`)}</g>{/if}
  {#if p>.58}
    {@const approach=ease(p,.58,.61)}
    {@const withdraw=ease(p,.69,.74)}
    {@const scoop=ease(p,.846,.875)}
    {@const amount=approach-withdraw+scoop}
    {@render utensil(bx+13*(withdraw-scoop),by+4-18*(withdraw-scoop),.69,amount)}
    <g transform="translate({bx} {by}) scale(1.48)" opacity={approach} style:filter={'sepia('+(.63*toast)+') saturate('+(1+.92*toast)+') brightness('+(1-.32*toast)+')'}>{@render breadCube(0,0)}</g>
    {@render fizz(bx,by,ease(p,.69,.71)*(1-lift),.63)}
    {#if p>.695}<g opacity={ease(p,.695,.73)}>{@render clock(247,51,'20 s',toast)}</g>{/if}
  {/if}
{/snippet}

{#snippet frying()}
  {@const camera=ease(p,0,.135)}
  {@const k=mix(1,.49,camera)}
  {@const bowlX=mix(153,64,camera)}
  {@const bowlY=mix(130,61,camera)}
  {@const hx=135}
  {@const hy=121+147*(1-camera)}
  {@const tx=249+128*(1-camera)}
  {@const ty=77}
  <g transform="translate({tx} {ty}) scale(.50 .55)">{@render tray(1,1,ease(p,.525,.55)*.32)}</g>
  <g transform="translate({bowlX} {bowlY}) scale({1.36*k} {k})">{@render bowl()}{@render flour()}</g>
  {@render hob(hx,hy,.77)}
  {#each batches as b (b)}
    {@const t=batchTime(b)}
    {@const gather=ease(t,.035,.115)}
    {@const load=ease(t,.12,.31)}
    {@const release=ease(t,.31,.405)}
    {@const brown=ease(t,.37,.655)}
    {@const center=bowlX+(b?5:-5)*k}
    {@const row=bowlY+(b?5:-7)*k}
    {@const pickup=ease(t,.66,.72)}
    {@const raised=ease(t,.71,.75)-ease(t,.85,.89)}
    {@const probe=ease(t,.735,.775)-ease(t,.832,.866)}
    {@const recollect=b===0?ease(t,.875,.903):0}
    {@const remove=b===0?ease(t,.902,.98):0}
    {@const settle=b===0?ease(t,.97,.999):0}
    {@const targetY=ty-.55*16}
    {@const x=mix(mix(center,hx,load),tx,remove)}
    {@const y=mix(mix(row,hy,load)-17*Math.sin(Math.PI*load),targetY,remove)-36*Math.sin(Math.PI*remove)}
    {@const taking=ease(t,0,.045)-ease(t,.37,.45)}
    {@render utensil(x+10*(1-gather)+15*release,y+3-21*(1-gather)-20*release,mix(.51,.89,load),taking)}
    {#if t>.63 && t<.89}{@render utensil(hx+12*(1-pickup),hy+bathY(1)+4-15*(1-pickup)-19*raised,.76,ease(t,.64,.69)-ease(t,.86,.89))}{/if}
    {#if b===0 && t>.872}{@render utensil(x+5*(1-recollect)+14*settle,y+4-12*(1-recollect)-11*settle,.85,ease(t,.872,.90)-ease(t,.977,1),10*settle)}{/if}
    {#each slots as j (j)}
      {@const i=b*3+j}
      {@const u=mix((prepX(i)-(b?5:-5))*k,4*(j-1),gather)}
      {@const dx=mix(mix(u,bathX(j),release),4*(j-1),recollect)}
      {@const dy=mix(mix(0,(j-1)*3,gather),bathY(j),release)}
      {@const size=mix(mix(.78*k,.69,load),.43,remove)}
      {@const px=x+mix(dx,.50*trayX(i),settle)}
      {@const py=y+mix(dy,(j-1)*3.2,recollect)*(1-settle)-(j===1?19*raised:0)}
      <g transform="translate({px} {py}) rotate({((j-1)*4)+5*Math.sin(Math.PI*load)}) scale({size*(j===1?1.06:1)} {size*.9})">{@render strip(i,1,brown)}</g>
      {@render fizz(px,py,ease(load,.94,1)*(1-recollect)*(1-(j===1?raised:0)),.72)}
    {/each}
    {#if probe>0}<g transform="translate({hx-171} {hy+bathY(1)-19*raised-134})" opacity={Math.min(1,4*probe)}>{@render thermometer(.68+.23*probe,'63°C')}</g>{/if}
    {#if t>.34 && t<.85}<g opacity={ease(t,.34,.39)-ease(t,.79,.85)}>{@render clock(229,33,'2 min',brown)}</g>{/if}
    {#if b===0 && remove>0 && remove<1}{@render drips(x,y+3,remove)}{/if}
  {/each}
{/snippet}
{#snippet draining()}
  {@const camera=ease(p,.045,.30)}
  {@const hx=mix(135,64,camera)}
  {@const hy=mix(121,87,camera)}
  {@const hk=mix(.77,.43,camera)}
  {@const tx=mix(249,208,camera)}
  {@const ty=mix(77,131,camera)}
  {@const kx=mix(.50,.79,camera)}
  {@const ky=mix(.55,.82,camera)}
  {@const reach=ease(p,.30,.41)}
  {@const gather=ease(p,.405,.475)}
  {@const lift=ease(p,.47,.585)}
  {@const carry=ease(p,.64,.82)}
  {@const spread=ease(p,.816,.885)}
  {@const leave=ease(p,.885,.975)}
  {@const x=mix(hx,tx,carry)}
  {@const y=mix(hy-26*lift,ty+13*ky,carry)-28*Math.sin(Math.PI*carry)}
  {@render hob(hx,hy,hk)}
  {#if camera<1}<g transform="translate({64-126*camera} {61-44*camera}) scale(.666 .49)">{@render bowl()}{@render flour()}</g>{/if}
  <g transform="translate({tx} {ty}) scale({kx} {ky})">{@render tray(1,1,.32+.33*spread)}</g>
  <g transform="translate({283+70*(1-camera)} 63) scale(.8)">{@render saltDish()}</g>
  {#each slots as i (i)}
    <g transform="translate({tx+trayX(i)*kx} {ty+trayY(i)*ky}) rotate({(i-1)*4}) scale({.86*kx*(i===1?1.06:1)} {.70*ky})">{@render strip(i,1,1)}</g>
  {/each}
  {#if reach>0}{@render utensil(x+16*(1-reach)+30*leave,y+4-16*(1-reach)-28*leave,.76,reach-leave,11*spread)}{/if}
  {#each slots as j (j)}
    {@const i=j+3}
    {@const size=mix(.69*hk/.77,.86*kx,carry)*(j===1?1.06:1)}
    {@const dx=mix(bathX(j)*hk/.77,(j-1)*5,gather)}
    {@const dy=mix(bathY(j)*hk/.77,(j-1)*3,gather)}
    {@const px=x+mix(dx,kx*trayX(i),spread)}
    {@const py=y+dy*(1-spread)}
    {#if spread>0}<ellipse cx={tx+kx*trayX(i)} cy={ty+ky*13+1} rx={17*spread} ry={4.6*spread} fill="#cfc39e" stroke="none"/>{/if}
    <g transform="translate({px} {py}) rotate({(j-1)*4}) scale({size} {size*.9})">{@render strip(i,1,1)}</g>
    {@render fizz(px,py,(1-lift)*.7,.73*hk/.77)}
  {/each}
  {#if lift>0 && p<.82}{@render drips(x,y,part(p,.47,.75))}{/if}
{/snippet}
{#snippet serving()}
  {@const shift=ease(p,0,.17)}
  {@const tx=mix(208,76,shift)}
  {@const ty=mix(131,66,shift)}
  {@const k=mix(.79,.47,shift)}
  {@const ky=mix(.82,.47,shift)}
  {@const plateOffset=112*(1-shift)}
  {@const clear=ease(p,.47,.57)}
  {@const saltMove=part(p,.49,.665)}
  {@const saltSweep=ease(saltMove,.24,.77)}
  {@const saltX=mix(277,85,ease(saltMove,0,.24))+100*saltSweep}
  {@const saltY=mix(59,76,ease(saltMove,0,.24))-17*Math.sin(Math.PI*ease(saltMove,0,.24))}
  {@const greens=part(p,.665,.89)}
  {@const dipArrival=ease(p,.835,.98)}
  <g transform="translate({tx-157*clear} {ty-33*clear}) scale({k} {ky})" opacity={1-clear}>{@render tray(1,1,.65)}</g>
  <g transform="translate(130 {133+plateOffset}) scale(1.31 1.64)">{@render plate()}</g>
  {#if shift<1}{@render hob(64-164*shift,87-20*shift,.43)}{/if}
  <g transform="translate({283+63*ease(p,.628,.70)} 63) scale(.80)">{@render saltDish()}</g>
  {#each batches as b (b)}
    {@const t=part(p,.14+b*.168,.308+b*.168)}
    {@const gather=ease(t,.04,.22)}
    {@const carry=ease(t,.24,.78)}
    {@const release=ease(t,.78,.94)}
    {@const x=mix(tx,130+(b?6:-7),carry)}
    {@const rowY=mix(ty+(b?13:-16)*ky,133+(b?9:-13)+plateOffset,carry)-26*Math.sin(Math.PI*carry)}
    {#if t>0 && t<1}{@render utensil(x+9*(1-gather)+19*release,rowY+3-19*(1-gather)-16*release,.74,ease(t,0,.08)-ease(t,.92,1))}{/if}
    {#each slots as j (j)}
      {@const i=b*3+j}
      {@const dx=mix(trayX(i)*k,(j-1)*5,gather)}
      {@const px=x+mix(dx,platterX(i)-130-(b?6:-7),release)}
      {@const py=rowY+mix((j-1)*3*gather,platterY(i)-133-(b?9:-13),release)}
      {@const size=mix(.86*k,.93,carry)*(j===1?1.06:1)}
      <g transform="translate({px} {py}) rotate({(j-1)*4+(b?-4:5)*release}) scale({size} {size*.86})">{@render strip(i,1,1)}</g>
    {/each}
  {/each}
  {#if saltMove>0 && saltMove<1}<g transform="translate({saltX+25*ease(saltMove,.8,1)} {saltY-34*ease(saltMove,.8,1)}) rotate({-44*saltSweep}) scale(.71)" opacity={ease(saltMove,0,.05)-ease(saltMove,.85,1)}>{@render spoon()}
    {#if saltSweep<1}<ellipse cy="-2" rx={10*(1-saltSweep)} ry={4*(1-saltSweep)} fill="#fff4da" stroke="none"/>{/if}
  </g>{/if}
  {#each saltSites as s (s.i)}
    {@const i=s.i%6}
    {@const at=.24+.39*(i%3)/2+.05*(s.i%2)}
    {@const fall=part(saltMove,at,at+.24)}
    {#if fall>0}<g transform="translate({mix(85+100*ease(at,.24,.77),platterX(i)+12*s.x,fall)} {mix(78,platterY(i)+1.4*s.y,fall*fall)}) scale(.64)">{@render salt(s.i)}</g>{/if}
  {/each}
  {#if greens>0}
    {@const lift=ease(greens,0,.14)}
    {@const tilt=ease(greens,.10,.39)-ease(greens,.77,.94)}
    {@const exit=ease(greens,.81,1)}
    {@const lipX=119-127*exit}
    {@const lipY=64-24*(1-lift)-29*exit}
    {#if exit<1}<g transform="translate({lipX} {lipY}) rotate({36*tilt}) scale(.49 .61) translate(-75 0)" opacity={lift-exit}>{@render plate()}</g>{/if}
    {#each toppers as s (s.i)}
      {@const i=s.i%6}
      {@const at=.22+.29*s.i/18}
      {@const slide=ease(greens,at-.14,at)}
      {@const fall=part(greens,at,at+.28)}
      {@const u=(-75+53*s.x)*.49*(1-slide)}
      {@const v=10*s.y*.61*(1-slide)}
      {@const rad=36*tilt*Math.PI/180}
      <g opacity={lift} transform="translate({mix(lipX+u*Math.cos(rad)-v*Math.sin(rad),platterX(i)+s.x*15,fall)} {mix(lipY+u*Math.sin(rad)+v*Math.cos(rad),platterY(i)-2+s.y*3,fall*fall)}) rotate({s.angle+19*fall}) scale({mix(.50,.71,fall)})">{@render garnish(s.i,s.i%3!==0)}</g>
    {/each}
  {/if}
  <g transform="translate({mix(367,260,dipArrival)} {mix(93,100,dipArrival)}) scale(.56 .62)">{@render dip()}</g>
{/snippet}

{#if step===9}{@render heating()}{:else if step===11}{@render frying()}{:else if step===12}{@render draining()}{:else if step===13}{@render serving()}{/if}
