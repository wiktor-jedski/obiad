<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { tongs, shaker } from './KatsuCoating.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { sage } from './SquashLinguineFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { crescent, squashCube, spots } from './SmokyLentilChiliWithSquashFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const ribs=[0,1,2,3], pieces=[0,1,2,3,4,5,6,7], bands=[-27,-13,0,13,27];
  const rows=spots.map((_,i)=>[73+58*(i%4),i<4?97:142]);
  const sourceBoard=(i:number)=>[77+49*(3-i%4),147-44*Math.floor(i/4)];
  const boardX=(i:number)=>-79+49*(i%4);
  const boardY=(i:number)=>-98+23*Math.floor(i/4);
  const placing=$derived(8*part(p,.012,.425));
  const herbs=$derived(part(p,.815,.98));
  const drizzle=$derived(part(p,.445,.68));
  const drizzleOrder=[0,1,2,3,7,6,5,4];
  const middle=$derived(ease(p,.31,.40)-ease(p,.66,.74));
  const parked=$derived((ease(p,.035,.16)-ease(p,.82,.96))*(1-middle));
  const roast=$derived(step===5?.49*ease(p,.19,.34)+.51*ease(p,.69,.87):0);
  const flipTime=$derived(8*part(p,.40,.66));
</script>

{#snippet slices()}
  {@const t=7*part(p,.025,.94)}
  {@const k=Math.min(6,Math.floor(t))}
  {@const f=t-k}
  {@const done=k+Number(f>=.56)}
  {@const edge=228-done*18}
  {@render board()}
  {#if done<7}
    <clipPath id="{id}-rest"><rect x="77" y="72" width={edge-77} height="60"/></clipPath>
    <g clip-path="url(#{id}-rest)">
      <path d="M83 94 Q90 86 110 86 L215 85 Q224 85 228 91 L229 108 Q215 123 172 123 L116 122 Q86 119 83 105Z" fill="#929559" stroke="#666c42"/>
      <path d="M84 94 Q90 86 111 86 L218 85 L227 90 Q217 102 201 104 L109 105Q91 104 84 99Z" fill="#fac46a" stroke="#b78241"/>
      <path d="M96 96Q100 91 118 91L216 89 Q207 96 190 97L118 100Z" fill="#d68f44" stroke="#bc7d3b" stroke-width="1"/>
      {#each ribs as r (r)}<path d="M{84+r*2} {100+r*4}Q110 {107+r*5} 152 {104+r*5}T232 {99+r*4}" fill="none" stroke={r%2?'#b8b478':'#68784a'} stroke-width="2.3"/>{/each}
    </g>
    <g transform="translate({edge-1} 101) scale(.28 .93)">{@render crescent()}</g>
  {/if}
  {#each pieces as i (i)}
    {@const cut=Math.min(i,6)}
    {#if t>=cut+.56}
      {@const release=ease(t,cut+.56,cut+.98)}
      {@const dest=sourceBoard(i)}
      <g transform="translate({mix(218-i*18,dest[0],release)} {mix(103,dest[1],release)-9*Math.sin(release*Math.PI)}) rotate({(i%2?7:-7)*release}) scale({mix(.30,.76,release)} {mix(.94,.73,release)})">{@render crescent()}</g>
    {/if}
  {/each}
  {#if p<.99}<g opacity={1-ease(p,.94,.99)}><ChefKnife transform="translate({210-18*mix(k,Math.min(6,k+1),ease(f,.80,1))} {77+45*(ease(f,.06,.56)-ease(f,.64,.82))}) rotate(-103) scale(.53) translate(48 22)"/></g>{/if}
{/snippet}

{#snippet trayful()}
  {@const s=step===5?mix(1,.66,parked):1}
  {@const cy=step===5?mix(146,102,parked):143}
  <g transform="translate(160 {cy}) scale({s})">
    <g transform="translate(-158 -111)">{@render tray()}</g>
    {#if step===4 && herbs>0 && herbs<1}
      <g transform={tipPose(herbs,3,-63,26,71)} opacity={ease(herbs,0,.08)-ease(herbs,.81,1)}>{@render bowl()}</g>
    {/if}
    {#each spots as pos,i (pos)}
      {@const set=step===4?ease(placing-i,.15,.69):1}
      {@const turn=step===5?ease(flipTime,i+.25,i+.73):0}
      {@const high=step===5?13*Math.sin(turn*Math.PI):0}
      {@const o=drizzleOrder.indexOf(i)}
      {@const shine=step===5?1:ease(drizzle,.18+.36*o/7,.26+.36*o/7)}
      <g transform="translate({mix(boardX(i),pos[0],set)} {mix(boardY(i),pos[1],set)-13*Math.sin(Math.PI*set)-high}) rotate({(i%2?7:-6)+turn*180}) scale(.77 {.55*(1-.64*Math.sin(turn*Math.PI))})">
        {@render crescent(roast,turn)}
        <path d="M-19 -5q2 8 7 11 M3 13q4 0 7 -2" fill="none" stroke="#ffdf84" stroke-width="2.4" opacity={shine*.84}/>
        {#if step===5 || p>.69}
          {@const at=.69+.069*(i%4)/3}
          {@const fall=step===5?1:part(p,at,at+.08)}
          {#if fall>0}<g transform="translate(0 {(63-143-pos[1])/.55*(1-fall*fall)})" stroke="#fff7de" stroke-width="2.1"><path d="M-12 8l1 .5 M6 13l1.2 -.5"/></g>{/if}
        {/if}
      </g>
      {#if i%3===0 && (step===5 || herbs>0)}
        {@const pose=step===5?`translate(${pos[0]+13} ${pos[1]+4})`:feedPose(herbs,3,-63,26,(i-3)/4,(3-i)/4,i/6,pos[0]+13,pos[1]+4)}
        <g transform="{pose} rotate({i*11-18}) scale(.44)" opacity={step===5?1:ease(herbs,0,.08)}>{@render sage(roast*.75)}</g>
      {/if}
    {/each}
    {#if step===4 && p<.445}
      {@const i=Math.min(7,Math.floor(placing))}
      {@const f=placing-i}
      {@const carry=ease(f,.15,.69)}
      {@const pass=ease(f,.74,1)}
      {@const next=Math.min(7,i+1)}
      {@const x=mix(mix(boardX(i),spots[i][0],carry),boardX(next),i<7?pass:0)}
      {@const y=mix(mix(boardY(i),spots[i][1],carry)-13*Math.sin(Math.PI*carry),boardY(next),i<7?pass:0)}
      <g transform="translate({x} {y-2-9*Math.sin(Math.PI*pass)}) scale(.52)" opacity={ease(p,0,.012)-ease(p,.425,.445)}>{@render tongs(1-ease(f,.02,.15)+ease(f,.69,.74))}</g>
    {/if}
    {#if step===5 && p>.39 && p<.672}
      {@const i=Math.min(7,Math.floor(flipTime))}
      {@const local=flipTime-i}
      {@const turn=ease(local,.25,.73)}
      {@const next=spots[Math.min(i+1,7)]}
      {@const pass=ease(local,.76,1)}
      <g transform="translate({mix(spots[i][0],next[0],pass)} {mix(spots[i][1],next[1],pass)-13*Math.sin(Math.PI*turn)-10*Math.sin(Math.PI*pass)}) scale(.61)" opacity={ease(p,.39,.402)-ease(p,.66,.672)}>{@render tongs(1-ease(local,.05,.22)+ease(local,.70,.78))}</g>
    {/if}
  </g>
{/snippet}

{#snippet arrange()}
  {#if p<.46}<g opacity={1-ease(p,.39,.46)} transform="translate(160 59) scale(.81 .58) translate(-160 -125)">{@render board()}</g>{/if}
  {@render trayful()}
  {#if p>.445 && p<.68}
    {@const sweep=7*part(drizzle,.215,.575)}
    {@const j=Math.min(6,Math.floor(sweep))}
    {@const a=spots[drizzleOrder[j]]}
    {@const b=spots[drizzleOrder[j+1]]}
    <g transform="translate({160+mix(a[0],b[0],sweep-j)} {143+mix(a[1],b[1],sweep-j)}) translate(-159 -120)" opacity={ease(drizzle,0,.07)}>{@render oilBottle(drizzle*.30)}</g>
  {/if}
  {#if p>.66 && p<.84}<g opacity={ease(p,.66,.69)-ease(p,.80,.84)}>{@render shaker(mix(80,240,part(p,.69,.76)),false,part(p,.66,.82))}</g>{/if}
{/snippet}

{#snippet cubeCuts()}
  {@const time=12*part(p,.025,.955)}
  {@const k=Math.min(11,Math.floor(time))}
  {@const f=time-k}
  {@render board()}
  {#each rows as pos,row (pos)}
    <g transform="translate({pos[0]} {pos[1]}) scale(.79)">
      {#each ribs as c (c)}
        {@const when=(row%4)*3+Math.min(c,2)+.10+.60*(pos[1]+10-78)/83}
        {@const release=ease(time,when,when+.23)}
        {@const x=(bands[c]+bands[c+1])/2}
        {@const y=c===0||c===3?0:12}
        <clipPath id="{id}-arc{row}-{c}"><rect x={bands[c]} y="-15" width={bands[c+1]-bands[c]} height="43"/></clipPath>
        <g transform="translate({(c-1.5)*7.0*release} {(c%2?4:-2)*release})">
          {#if release<1}<g clip-path="url(#{id}-arc{row}-{c})" opacity={1-release}>{@render crescent(1,1)}</g>{/if}
          {#if time>when}<g transform="translate({x} {y}) rotate({(c%2?13:-13)*release}) scale(.99)" opacity={release}>{@render squashCube(row+c)}</g>{/if}
        </g>
      {/each}
    </g>
  {/each}
  {@const bank=Math.floor(k/3)}
  {@const col=k%3}
  {@const next=Math.min(11,k+1)}
  {@const w=ease(f,.76,1)}
  {#if p<.99}<g opacity={1-ease(p,.955,.99)}><ChefKnife transform="translate({mix(rows[bank][0]+.79*bands[1+col],rows[Math.floor(next/3)][0]+.79*bands[next%3+1],w)} {78+83*(part(f,.10,.70)-ease(f,.75,.91))}) rotate(-104) scale(.54) translate(48 22)"/></g>{/if}
{/snippet}

{#if step===3}{@render slices()}
{:else if step===4}{@render arrange()}
{:else if step===5}
  {@const shut=ease(p,.155,.20)-ease(p,.29,.315)+ease(p,.74,.77)-ease(p,.81,.84)}
  <KitchenOven heat={1} setting="205°C" door={1-shut} timing="20–30 min">{@render trayful()}</KitchenOven>
  {#if p>.84}<g transform="translate(155 118)">{@render steam(p,.63*ease(p,.84,.94))}</g>{/if}
{:else if step===16}{@render cubeCuts()}{/if}
