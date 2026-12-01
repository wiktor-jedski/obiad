<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import ShopskaSalad from './ShopskaSalad.svelte';
  import { bread } from './BreadOmeletteFood.svelte';
  import { board, bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { breadCube, cubes, breadY } from './TiroleanDumplingsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const xs=[-53,-35,-17,0,17,35,53], ys=[-41,-21,-1,19,40];
  const rows=[0,1,2,3], cols=[0,1,2,3,4,5];
  const loaf=$derived(step===5);
  const cut=$derived(part(p,.012,loaf?.585:.52));
  const along=$derived(part(cut,.025,.365)*3);
  const across=$derived(part(cut,.45,.93)*5);
  const rowCuts=$derived(Math.min(3,Math.floor(along+.46)));
  const colCuts=$derived(Math.min(5,Math.floor(across+.46)));
  const switchAxis=$derived(ease(cut,.38,.45));
  const onColumns=$derived(cut>=.45);
  const clock=$derived(onColumns?across:along);
  const maxStroke=$derived(onColumns?4:2);
  const stroke=$derived(Math.min(maxStroke,Math.floor(clock)));
  const phase=$derived(clock-stroke);
  const down=$derived(ease(phase,.035,.54)-ease(phase,.60,.82));
  const lines=$derived(onColumns?xs:ys);
  const line=$derived(mix(lines[stroke+1],lines[1+Math.min(maxStroke,stroke+1)],ease(phase,.82,1)));
  const frame=$derived(ease(p,loaf?.60:.52,loaf?.735:.62));
  const tilt=$derived(loaf?25*ease(p,.705,.806):0);
  const theta=$derived(tilt*Math.PI/180);
  const away=$derived(loaf?ease(p,.93,1):0);
  const scale=$derived(mix(1,loaf?.57:.55,frame));
  const bx=$derived(mix(160,82,frame)-180*away);
  const by=$derived(mix(119,loaf?65:119,frame)-60*away);
  const bowlX=$derived(200-40*away);
  const lip=133;
</script>

{#snippet bulb(y:number, flip:number)}
  <g transform="translate(0 {y}) scale({flip} 1)">
    <path d="M-44 -1 Q-36 -2 -32 -6 Q-21 -15 -3 -14 Q14 -17 29 -10 Q40 -6 39 2 Q40 10 24 13 Q1 17 -17 12 Q-29 9 -34 4 L-44 2Z" fill="#ecd3d6" stroke="#9d7284" stroke-width="1.7"/>
    <path d="M-33 -1 Q-7 -14 27 -7 M-31 1 Q-5 -5 30 -1 M-31 2 Q-6 10 26 6 M-21 7 Q2 14 21 9" fill="none" stroke="#c59caa" stroke-width="1.55"/>
    <path d="M-20 -7 Q-7 -13 8 -11 M34 -3 Q39 0 34 4" fill="none" stroke="#fff0e2" stroke-width="2"/>
  </g>
{/snippet}

<defs>
  <g id="{id}-food">{#if loaf}<g transform="scale(1.48 2.19)">{@render bread()}</g>{:else}{@render bulb(-15,1)}{@render bulb(15,-1)}{/if}</g>
  <filter id="{id}-edge" x="-20%" y="-30%" width="140%" height="160%"><feFlood flood-color={loaf?'#c5a677':'#c8a9b0'}/><feComposite in2="SourceGraphic" operator="in"/></filter>
</defs>
{#if loaf && frame>0}
  <g transform="translate({mix(403,bowlX,frame)} 132)">{@render bowl()}</g>
{/if}
<g transform="translate({bx} {by}) rotate({tilt}) scale({scale}) translate(-160 -119)">{@render board()}</g>
<!-- Fixed-size source partitions: each blade contact opens only the cut just made. -->
{#each rows as row (row)}
  {#if row<=rowCuts}
    {@const y0=ys[row]}
    {@const y1=row===rowCuts?ys[4]:ys[row+1]}
    {@const gy=row<3?-(3-row)*10*ease(along,row+.54,row+.92):0}
    {#each cols as col (col)}
      {#if col<=colCuts}
        {@const x0=xs[col]}
        {@const x1=col===colCuts?xs[6]:xs[col+1]}
        {@const gx=col<5?-(5-col)*4.3*ease(across,col+.54,col+.92):0}
        {@const cx=(x0+x1)/2}
        {@const cy=(y0+y1)/2}
        {@const pcx=cx-.27*cy}
        {@const pcy=.62*cy}
        {@const i=row*6+col}
        {@const at=.759+(5-col)*.022+row*.008}
        {@const slide=loaf?ease(p,at-.044,at):0}
        {@const drop=loaf?part(p,at,at+.08):0}
        {@const gather=loaf?0:frame}
        {@const dx=mix(mix(13+pcx+gx-.27/.62*gy,8+52*cubes[i].x,gather),lip,slide)*scale}
        {@const dy=mix(mix(14+pcy+gy,17*cubes[i].y,gather),17,slide)*scale}
        {@const tx=mix(bx+dx*Math.cos(theta)-dy*Math.sin(theta),bowlX+54*cubes[i].x,drop)}
        {@const ty=mix(by+dx*Math.sin(theta)+dy*Math.cos(theta),132+breadY(cubes[i].x,cubes[i].y),drop*drop)}
        <clipPath id="{id}-cut{row}-{col}"><rect x={x0} y={y0} width={x1-x0} height={y1-y0}/></clipPath>
        <g transform="translate({tx} {ty}) rotate({mix(tilt,cubes[i].angle*.68,Math.max(drop,gather))}) scale({mix(scale,.68,drop)}) translate({-pcx} {-pcy})" opacity={1-ease(drop,.76,1)}>
          <defs><g id="{id}-piece{row}-{col}" transform="matrix(1 0 -.27 .62 0 0)" clip-path="url(#{id}-cut{row}-{col})"><use href="#{id}-food"/></g></defs>
          {#each [6,4,2] as z (z)}<use href="#{id}-piece{row}-{col}" transform="translate(0 {z*(loaf?1:.58)})" filter="url(#{id}-edge)"/>{/each}
          <use href="#{id}-piece{row}-{col}"/>
        </g>
        {#if drop>.76}<g transform="translate({tx} {ty}) rotate({cubes[i].angle*.68})" opacity={ease(drop,.76,1)}>{@render breadCube(cubes[i].i)}</g>{/if}
      {/if}
    {/each}
  {/if}
{/each}
{#if cut<1}
  {@const tX=mix(-54-.27*(onColumns?ys[3]:line),(onColumns?line:xs[1])-.27*40,switchAxis)}
  {@const tY=mix(.62*(onColumns?ys[3]:line),.62*40,switchAxis)}
  <g opacity={1-ease(cut,.94,1)}>
    <ChefKnife transform="translate({173+tX} {133+tY-mix(33,18,switchAxis)*(1-down)}) rotate({mix(-15,-84,switchAxis)}) scale({mix(1.34,.98,switchAxis)}) translate(48 22)"/>
  </g>
{/if}
{#if !loaf && frame>0}
  <g transform="translate({mix(420,231,frame)} 119) scale(.60) translate(-160 -119)"><ShopskaSalad step={7} progress={part(p,.61,.985)}/></g>
{/if}
