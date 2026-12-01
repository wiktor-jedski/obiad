<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import KitchenOven from './KitchenOven.svelte';
  import { board, spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { tomato } from './RatatouilleFood.svelte';
  import { season } from './EggplantAdoboFood.svelte';
  import { lemonSqueeze } from './TarbesSaladFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tray } from './FalafelPitaFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { salad, saladPiece, sheet, berths, parcel } from './TunaAndEggBriksFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const foods=[{x:78,y:103},{x:151,y:103},{x:78,y:146},{x:151,y:146},{x:233,y:128}];
  const rows=[0,1], cols=[0,1,2], xs=[-32,-8,8,32], ys=[-26,0,26];
</script>

{#snippet cucumber()}
  <path d="M-23 -17 Q-4 -21 19 -17 Q28 -16 29 -.5 Q30 11 22 17 Q0 21 -24 17Z" fill="#568451" stroke="#3f643f"/>
  <path d="M-17 -12 Q0 -16 17 -13 M-18 10 Q1 13 19 9 M1 3 l16 -2" fill="none" stroke="#9ab46a" stroke-width="2.3"/>
  <ellipse cx="-23" cy="0" rx="8" ry="17" fill="#d5e59d" stroke="#598347"/>
  <path d="m-24 -9 2 3 m-5 5 2 1 m-3 5 3 -2 m1 8 2 -3" stroke="#a8bf77" stroke-width="2"/>
{/snippet}

{#snippet chop()}
  {@const run=15*part(p,.035,.94)}
  <g transform="translate(205 -7) scale(.34)"><KitchenOven heat={1} setting="200°C"><g transform="translate(160 124) scale(.67 .34) translate(-158 -144)">{@render sheet(1,.6)}</g></KitchenOven></g>
  {@render board()}
  {#each foods as item,i (item)}
    {@const work=Math.max(0,Math.min(3,run-3*i))}
    {@const halves=work>=.69}
    {@const split=ease(work,.69,.97)}
    <defs>
      <g id="{id}-veg{i}">{#if i<4}{@render tomato(0)}{:else}{@render cucumber()}{/if}</g>
      <mask id="{id}-skin{i}" maskUnits="userSpaceOnUse" x="-35" y="-28" width="70" height="56" style="mask-type:alpha"><use href="#{id}-veg{i}"/></mask>
    </defs>
    <g transform="translate({item.x} {item.y}) scale({i===4?.91:.76})">
      {#each rows as r (r)}{#if r===0 || halves}
        {@const hit=r===0?.41:.67}
        {@const last=work<1+hit?0:work<2+hit?1:2}
        {#each cols as c (c)}{#if c<=last}
          {@const right=c===last?32:xs[c+1]}
          {@const bottom=halves?ys[r+1]:26}
          {@const freed=ease(work,1+Math.min(c,1)+hit,1+Math.min(c,1)+hit+.24)}
          {@const cx=c===0?-18:c===1?0:19}
          {@const cy=r===0?-9:9}
          {@const dx=((c-1)*7+((r+i)%3-1)*2)*freed}
          {@const dy=(r===0?-3:3)*split+((c*2+r+i)%5-2)*1.4*freed}
          {@const angle=(((c+1)*29+r*17+i*31)%75-37)*freed}
          <clipPath id="{id}-bit{i}-{c}-{r}"><rect x={xs[c]} y={ys[r]} width={right-xs[c]} height={bottom-ys[r]}/></clipPath>
          <g transform="translate({dx} {dy}) rotate({angle} {cx} {cy})">
            {#if freed<1}
              <g clip-path="url(#{id}-bit{i}-{c}-{r})" opacity={1-freed}>
                <use href="#{id}-veg{i}"/>
                {#if halves}<path mask="url(#{id}-skin{i})" d="M-32 0 H32" fill="none" stroke={i===4?'#d5e59d':'#fa9d6d'} stroke-width="5"/>{/if}
              </g>
            {/if}
            {#if freed>0}<g transform="translate({cx} {cy}) scale(1.45 1.65)" opacity={freed}>{@render saladPiece(i===4?0:1)}</g>{/if}
          </g>
        {/if}{/each}
      {/if}{/each}
    </g>
  {/each}
  {#if p<.975}
    {@const which=Math.min(14,Math.floor(run))}
    {@const f=run-which}
    {@const item=foods[Math.floor(which/3)]}
    {@const k=which%3}
    {@const next=Math.min(14,which+1)}
    {@const nextItem=foods[Math.floor(next/3)]}
    {@const nextK=next%3}
    {@const scale=which>=12?.91:.76}
    {@const pass=part(f,.1,.69)}
    {@const travel=ease(f,.73,1)}
    {@const startX=(cut:number)=>cut===0?34:xs[cut]}
    {@const x=mix(item.x+scale*(startX(k)-(k===0?68*pass:0)),nextItem.x+(next>=12?.91:.76)*startX(nextK),travel)}
    {@const y=mix(item.y+scale*(k?-28+56*pass:0),nextItem.y-(nextK?28:0)*(next>=12?.91:.76),travel)-14*Math.sin(Math.PI*travel)-(which===0?13*(1-ease(f,0,.1)):0)}
    <g opacity={1-ease(p,.94,.975)}><ChefKnife transform="translate({x} {y}) rotate({mix(k?-102:-44,nextK?-102:-44,travel)}) scale(.54) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet dress()}
  {@const dose=ease(p,.04,.16)-ease(p,.22,.33)}
  {@const tilt=ease(p,.18,.27)}
  {@const off=ease(p,.32,.4)}
  {@const toss=part(p,.47,.97)}
  <g transform="translate(158 121) scale(1.33 1.25)">{@render bowl()}{@render salad(toss)}</g>
  {#if p<.41}
    <g transform="translate({134+60*off} {79-62*off}) rotate({-35*tilt}) scale(.89)" opacity={1-off}>{@render spoon()}
      <ellipse rx={12*dose} ry={4.6*dose} transform="rotate(-20)" fill="#eccd65" stroke="none"/>
    </g>
    {@render lemonSqueeze(part(p,0,.23),133,39,76,.69)}
    {@const flow=ease(p,.20,.25)-ease(p,.29,.34)}
    {#if flow>0}<path d="M125 85 Q127 101 127 119" fill="none" stroke="#e9cf79" stroke-width={3.1*flow}/>{/if}
  {/if}
  {@render season('salt',part(p,.30,.45),140,118)}{@render season('pepper',part(p,.37,.52),180,117)}
  {#if toss>0 && toss<1}
    {@const batch=toss<.5?0:1}
    {@const phase=toss*2-batch}
    {@const from=batch?40:-40}
    {@const swing=ease(phase,.12,.8)}
    {@const reach=ease(phase,.01,.14)-ease(phase,.82,1)}
    <g transform="translate({158+mix(from,-from*.54,swing)} {116-28*Math.sin(Math.PI*swing)-35*(1-reach)}) scale(1.05)" opacity={reach}>{@render tongs(1-ease(phase,.10,.26)+ease(phase,.66,.85))}</g>
  {/if}
{/snippet}

{#snippet jam(amount:number)}
  {#if amount>0}<g transform="scale({Math.sqrt(amount)} {amount})">
    <path d="M-28 1 Q-30 -3 -20 -6 Q-21 -10 -11 -9 Q-5 -14 2 -11 Q9 -13 14 -8 Q28 -9 27 -3 Q35 5 19 7 Q-2 12 -23 7 Q-30 6 -28 1Z" fill="#db852e" stroke="#b16729" stroke-width="1.2"/>
    <path d="M-19 -3 q4 -4 10 -3 q0 6 -10 6Z M-1 -6 q8 -5 11 0 q-4 5 -11 4Z M11 2 q3 -4 10 -2 q-3 5 -10 4Z" fill="#eda64a" stroke="#d78a39" stroke-width="1"/><path d="M-21 -1 q5 -3 8 -2 m13 -4 5 -1 m8 9 4 -1" fill="none" stroke="#ffcc7b" stroke-width="1.7"/>
  </g>{/if}
{/snippet}

{#snippet serve()}
  {@const move=8*part(p,.015,.60)}
  {@const trayOut=ease(p,.59,.7)}
  {@const saladIn=ease(p,.58,.77)}
  <g transform="translate({85-190*trayOut} {56-47*trayOut}) scale(.55 .44) translate(-158 -113)">{@render tray()}</g>
  <g transform="translate(127 136) scale(1.22 1.70)">{@render plate()}</g>
  {#each berths as b,i (b)}
    {@const carry=ease(move-i,.1,.79)}
    {@const x=mix(85+.55*(b.x-158),60+44*(i%4),carry)}
    {@const y=mix(56+.44*(b.y-113),i<4?128:149,carry)-23*Math.sin(Math.PI*carry)}
    <g transform="translate({x} {y}) scale({mix(.24,.38,carry)}) rotate({(i%3-1)*7*carry})">{@render parcel(1,1,1)}</g>
  {/each}
  {#if move<8}
    {@const i=Math.floor(move)}
    {@const f=move-i}
    {@const b=berths[i]}
    {@const carry=ease(f,.1,.79)}
    {@const lift=1-ease(f,0,.12)+ease(f,.80,1)}
    {@const x=mix(85+.55*(b.x-158),60+44*(i%4),carry)}
    {@const y=mix(56+.44*(b.y-113),i<4?128:149,carry)-23*Math.sin(Math.PI*carry)}
    <g transform="translate({x} {y-2-15*lift}) scale(.57)" opacity={1-lift}>{@render tongs(lift)}</g>
  {/if}
  <g transform="translate({252+121*(1-saladIn)} {92-20*(1-saladIn)}) scale(.74 .72)">{@render bowl()}{@render salad(1)}</g>
  {@const add=4*part(p,.75,.98)}
  {@const k=Math.min(3,Math.floor(add))}
  {@const f=add-k}
  {@const drop=ease(f,.45,.73)}
  <g transform="translate(256 149) scale(.47 .49)">{@render bowl()}<g transform="scale(1.75 1.01)">{@render jam((k+drop)/4)}</g></g>
  {#if add>0 && add<4}
    {@const down=ease(f,.04,.43)-ease(f,.78,.99)}
    <g transform="translate({256+30*(1-down)} {141-35*(1-down)}) rotate({-25*drop}) scale(.61)" opacity={ease(f,0,.16)-ease(f,.82,1)}>{@render spoon()}<g transform="translate(0 -3) scale(.44)">{@render jam(1-drop)}</g></g>
  {/if}
  <g opacity={.65*ease(move,1,4)}>{@render steam(109,102,p)}</g>
{/snippet}

{#if step===16}{@render chop()}{:else if step===17}{@render dress()}{:else if step===18}{@render serve()}{/if}
