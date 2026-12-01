<svelte:options namespace="svg" />

<script lang="ts">
  import SoupVessel from './SoupVessel.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { ear, ears, platter } from './GrilledCornWithGarlicMayoGratedCheeseFood.svelte';
  let {step, progress:p, id}: {step:number;progress:number;id:string}=$props();
  const waterX=(i:number)=>(i-2.5)*16.4;
  const waterY=(i:number)=>(i-2.5)*.75;
  const angle=(i:number)=>-66+i%3*3;
  const bubbles=[-46,-34,-22,-9,6,16,29,39,48,21,-29];
  const bars=Array.from({length:17},(_,i)=>-112+14*i);
  const coal=Array.from({length:42},(_,i)=>({x:-85+i%10*19+5*(Math.floor(i/10)%2),y:-27+Math.floor(i/10)*14,a:(i%4-1.5)*10}));
</script>

{#snippet pot(heat:number, taken:number)}
  <g transform="translate(-160 -112)"><SoupVessel fill="#8bbdc5"/></g>
  <clipPath id="{id}-water"><ellipse rx="60" ry="15.4"/></clipPath>
  <g clip-path="url(#{id}-water)">
    {#each ears as pos,i (pos)}
      {#if i>=taken}<g transform="translate({waterX(i)} {waterY(i)+heat*.8*Math.sin(p*43+i)}) rotate({angle(i)}) scale(.29 .43)">{@render ear(id,i)}</g>{/if}
    {/each}
    <path d="M-61 -3 Q-45 3 -32 -.6 T-2 .2 T25 .6 T61 -3 V18 H-61Z" fill="#8ecad2" stroke="none" opacity=".36"/>
    <path d="M-52 .6 q8 1.8 15 .2 M-1 6 q8 -1.6 14 .3 M34 -5 q9 -1 13 .6" fill="none" stroke="#d5ebe8" stroke-width="1.3"/>
    {#each bubbles as bx,i (i)}
      {@const f=(i*.217+p*8)%1}
      <ellipse cx={bx+f*1.6} cy={(i*7%16)-4-5*f} rx={1+2.6*f} ry={.8+1.2*f} fill="none" stroke="#f1f8e9" stroke-width="1.1" opacity={heat*(1-f)}/>
    {/each}
  </g>
{/snippet}

{#snippet boil()}
  {@const lift=ease(p,.62,.75)-ease(p,.79,.91)}
  {@const move=ease(p,.66,.89)}
  {@const heat=ease(p,.025,.22)-ease(p,.62,.81)}
  {@render burner(89,173,.15+.85*heat-.15*ease(p,.62,.8))}
  <g transform="translate({mix(89,225,move)} {110-12*lift}) scale(1.02 1.18)">
    {@render pot(heat,0)}
    <g opacity={Math.max(heat,.36*ease(p,.4,.7))}>{@render steam(1,-16,p)}</g>
  </g>
  {@render clock(91,50,'5 min',part(p,.12,.64))}
{/snippet}

{#snippet dry()}
  {@const pick=6*part(p,.015,.60)}
  {@const pat=3*part(p,.60,.895)}
  {@const zoom=ease(p,.897,.985)}
  {@const px=mix(221,160,zoom)}
  {@const py=mix(124,125,zoom)}
  {@const size=mix(.70,1,zoom)}
  {@const potX=72-156*zoom}
  {@const potY=112}
  {@const k=Math.min(5,Math.floor(pick))}
  {@const f=pick-k}
  {@const pluck=ease(f,.17,.74)}
  <g transform="translate({potX} {potY}) scale(.76 .85)">{@render pot(0,k+Number(f>=.17))}</g>
  <g transform="translate({px} {py}) scale({size})">{@render platter()}</g>
  {#each ears as pos,i (pos)}
    {@const local=part(pick-i)}
    {@const carry=ease(local,.17,.74)}
    {@const x=mix(potX+.76*waterX(i),px+size*pos[0],carry)}
    {@const y=mix(potY+.85*waterY(i),py+size*pos[1],carry)-43*Math.sin(Math.PI*carry)}
    {#if local>=.17}
      <g transform="translate({x} {y}) rotate({mix(angle(i),-8,carry)}) scale({mix(.23,.81*size,carry)} {mix(.34,.81*size,carry)})">
        {@render ear(id,i)}
        <g opacity={1-ease(pat,Math.floor(i/2)+.32,Math.floor(i/2)+.57)} fill="#bee3e8" stroke="#80aebc" stroke-width=".8">
          <path d="M-28 -7 q-5 5 -2 6 q5 1 2 -6Z M12 0 q-4 4 -1 6 q4 1 1 -6Z M27 -7 q-5 4 -1 5 q4 0 1 -5Z"/>
        </g>
      </g>
      {#if carry>0 && carry<.9}{#each [-7,6] as dx,j (dx)}
        {@const drop=(carry*3+.4*j)%1}
        <ellipse cx={x+dx} cy={y+7+20*drop} rx="1.1" ry="2.3" fill="#a4ccd5" stroke="none" opacity={1-drop}/>
      {/each}{/if}
    {/if}
  {/each}
  {#if p<.603}
    {@const x=mix(potX+.76*waterX(k),px+size*ears[k][0],pluck)}
    {@const y=mix(potY+.85*waterY(k),py+size*ears[k][1],pluck)-43*Math.sin(Math.PI*pluck)}
    <g transform="translate({mix(x,potX+.76*waterX(Math.min(k+1,5)),ease(f,.81,1))} {y-24*(1-ease(f,0,.16))-34*ease(f,.75,.91)}) rotate(-11) scale(.72)" opacity={1-ease(p,.57,.602)}>{@render tongs(1-ease(f,.04,.16)+ease(f,.74,.83))}</g>
  {/if}
  {#if p>=.60 && p<.92}
    {@const row=Math.min(2,Math.floor(pat))}
    {@const beat=pat-row}
    {@const touch=ease(beat,.12,.37)-ease(beat,.57,.88)}
    <g transform="translate({px+2*Math.sin(beat*Math.PI)} {py-17+17*(row+ease(beat,.81,1)*(row<2?1:0))-26*(1-touch)}) scale(1.11 {.62-.11*touch})" opacity={ease(p,.60,.626)-ease(p,.876,.92)}>{@render towel(part(pat/3))}</g>
  {/if}
{/snippet}

{#snippet barbecue()}
  <g stroke="#414b4b" stroke-width="2">
    <path d="M-49 22 l-8 51 6 1 14 -52 M45 21 l11 53 6 -1 -6 -54" fill="#a0aeac"/>
    <path d="M-88 -1 Q-84 47 -25 55 Q0 62 32 52 Q83 42 88 -1Z" fill="#486169"/>
    <path d="M-75 18 Q-64 35 -47 39" stroke="#a4bab8" stroke-width="2.5" fill="none"/>
    <ellipse rx="89" ry="39" fill="#343738"/>
    <clipPath id="{id}-rack"><ellipse rx="85" ry="35.5"/></clipPath>
    <g clip-path="url(#{id}-rack)">
      {#each coal as c,i (c)}<g transform="translate({c.x} {c.y}) rotate({c.a})"><path d="m-9 -4 5 -4 8 1 6 5 -4 6 -11 -1Z" fill={i%3?'#765647':'#a35c3a'} stroke="#3f3c38" stroke-width="1.3"/><path d="m-6 2 4 2 5 -1 3 -3" fill="none" stroke={i%3?'#c37849':'#ef9b55'} stroke-width="1.7"/></g>{/each}
      {#each bars as x (x)}<path d="M{x-14} -39 l31 79" fill="none" stroke="#424748" stroke-width="4.4"/><path d="M{x-15} -39 l31 79" fill="none" stroke="#9ca3a0" stroke-width="1.45"/>{/each}
    </g>
    <ellipse rx="88" ry="38" fill="none" stroke="#849797" stroke-width="2.4"/>
  </g>
{/snippet}

{#snippet grill()}
  {@const turn=6*part(p,.04,.52)}
  {@const unload=6*part(p,.54,.865)}
  {@const zoom=ease(p,.87,.98)}
  {@const gx=105-200*zoom}
  {@const gy=109}
  {@const px=mix(255,160,zoom)}
  {@const py=mix(131,125,zoom)}
  {@const size=mix(.47,1,zoom)}
  <g transform="translate({gx} {gy})">{@render barbecue()}</g>
  <g opacity={1-ease(p,.53,.57)}>{@render clock(242,40,'5 min',part(p,.04,.53))}</g>
  <g transform="translate({px} {py}) scale({size})">{@render platter()}</g>
  {#each ears as pos,i (pos)}
    {@const rot=ease(turn,i+.19,i+.76)}
    {@const carry=ease(unload,i+.15,i+.74)}
    {@const x=mix(gx+.83*pos[0],px+size*pos[0],carry)}
    {@const y=mix(gy+.80*pos[1],py+size*pos[1],carry)-31*Math.sin(carry*Math.PI)-5*Math.sin(rot*Math.PI)}
    <g transform="translate({x} {y}) rotate({-8+4*Math.sin(rot*Math.PI)}) scale({mix(.68,.81*size,carry)} {mix(.68,.81*size,carry)*(1-.18*Math.sin(rot*Math.PI))})">{@render ear(id,i,1,true,rot)}</g>
  {/each}
  {#if p<.875}
    {@const removing=p>=.53}
    {@const t=removing?unload:turn}
    {@const n=Math.min(5,Math.floor(t))}
    {@const f=t-n}
    {@const roll=ease(f,.19,.76)}
    {@const carry=removing?ease(f,.15,.74):0}
    {@const raised=21*(1-ease(f,.015,.17))+23*ease(f,.75,.91)}
    {@const x=mix(gx+ears[n][0]*.83,px+size*ears[n][0],carry)}
    {@const y=mix(gy+ears[n][1]*.8,py+size*ears[n][1],carry)-31*Math.sin(carry*Math.PI)-(removing?0:5*Math.sin(roll*Math.PI))}
    {@const travel=ease(f,.78,1)}
    {@const next=(n+1)%6}
    <g transform="translate({mix(x,gx+.83*ears[next][0],travel)} {mix(y,gy+.8*ears[next][1],travel)-raised}) rotate({removing?6:8-17*Math.sin(roll*Math.PI)}) scale(.72)" opacity={1-ease(p,.856,.875)}>{@render tongs(1-ease(f,.01,.17)+ease(f,.74,.84))}</g>
  {/if}
{/snippet}

{#if step===1}{@render boil()}{:else if step===7}{@render dry()}{:else if step===10}{@render grill()}{/if}
