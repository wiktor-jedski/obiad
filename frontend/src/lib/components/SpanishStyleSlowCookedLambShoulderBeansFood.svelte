<svelte:options namespace="svg" />
<script module lang="ts">
  import { ease, mix, part } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { pan } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { oil } from './BeefBourguignonFood.svelte';
  import { gigante } from './GigantesPlakiFood.svelte';
  import { olive } from './AjiFood.svelte';
  import { carrotBit } from './EasyWhiteBeanSoupFood.svelte';
  import { onionDie } from './ZucchiniKitchen.svelte';

  export { shoulder, bone, bulb, garlicFace, paper, pepper, pepperBit, aromatic, pulse, casserole, broth, shreds, rubPaste };
  export const lambShape='M-60 3 Q-64 -9 -57 -19 Q-51 -31 -39 -33 Q-29 -40 -12 -36 Q6 -39 20 -29 Q33 -26 42 -14 Q46 -8 57 -3 Q65 0 62 9 Q58 18 42 17 Q32 17 20 24 Q4 34 -12 29 Q-34 34 -50 24 Q-61 20 -60 3Z';
  export const scores=[[-48,-13],[-24,-22],[0,-19],[21,-8],[-34,3],[-9,2],[13,7]];
  const specks=sites(76), cloves=sites(8);
  const pasteSpecks=specks.slice(0,30);
  export const roots=sites(26), pulses=sites(47), leaves=sites(23);
  export const garlicPositions=[[-49,-5,18],[49,4,-21]];
  export const strips=sites(52).map(s=>({...s,group:Math.floor(s.i/11),long:10+(s.i*7%11)}));
</script>

{#snippet bone()}
  <path d="M34 10l21 -7q6 -2 9 -9q2 -5 7 -4q5 1 4 5q6 -2 8 3q2 5 -5 8q-8 0 -12 4l-16 8Z" fill="#ebdbb5" stroke="#9b7c61" stroke-width="1.7"/>
  <path d="M47 13l17 -7 5 -5" fill="none" stroke="#fff0cb" stroke-width="2.3"/>
{/snippet}
{#snippet shoulder(id:string, cut:number, rub:number, cook=0, withBone=true)}
  {#if withBone}{@render bone()}{/if}
  <clipPath id="{id}-lamb"><path d={lambShape}/></clipPath>
  <path d={lambShape} fill={`hsl(${9+12*cook} ${42+3*cook}% ${61-30*cook}%)`} stroke="#764838"/>
  <g clip-path="url(#{id}-lamb)">
    <path d="M-61 6Q-53 21 -34 22Q-24 26 -6 22Q10 26 23 14Q41 7 61 5L65 32H-65Z" fill={`hsl(${8+10*cook} 39% ${50-25*cook}%)`} stroke="none"/>
    <path d="M-60 -9Q-57 -26 -45 -32Q-35 -38 -24 -34Q-8 -40 6 -33Q23 -31 32 -21Q24 -21 19 -18Q9 -22 3 -18Q-1 -13 -14 -17Q-24 -20 -34 -13Q-43 -8 -49 -12Q-54 -12 -60 -5Z" fill={`hsl(${32-4*cook} 49% ${84-39*cook}%)`} stroke="#b08871" stroke-width="1.35"/>
    <path d="M-52 -4q11 6 19 0t21 -7m-24 29q9 -5 16 -4t19 -10m8 6q14 -12 28 -12" fill="none" stroke={`hsl(32 57% ${83-27*cook}%)`} stroke-width="2.6"/>
    <path d="M-55 1q8 6 18 2m25 10q8 -1 13 -7m28 -11q9 -2 16 2" fill="none" stroke="#924f46" stroke-width="1.4"/>
    {#each [0,1,2] as band (band)}
      {@const amount=ease(part(rub,band/3,(band+1)/3),0,.87)}
      {#if amount>0}
        <svg x={band%2?66-132*amount:-66} y={-40+25*band} width={132*amount} height="25" overflow="hidden">
          <g transform="translate({band%2?-66+132*amount:66} {40-25*band})">
            <path d={lambShape} fill={`hsl(${11+11*cook} ${63-17*cook}% ${43-18*cook}%)`} opacity=".91" stroke="none"/>
            <path d="M-55 -13q6 -13 21 -16m7 -1q12 -4 23 1m-28 34q10 -4 17 -8m15 17q8 -10 19 -10m11 -10q8 -1 13 3" fill="none" stroke={`hsl(24 63% ${62-17*cook}%)`} stroke-width="2.7"/>
            {#each specks as s (s.i)}<path d={s.i%3?'m-1 0 2 -.6':'m-1.6 .8 2.4 -2.3'} transform="translate({64*s.x} {-3+35*s.y}) rotate({s.angle})" fill="none" stroke={s.i%3?'#e59b62':'#6d6237'} stroke-width={s.i%3?1.1:1.55}/>{/each}
          </g>
        </svg>
      {/if}
    {/each}
    {#each scores as s,i (s)}
      {@const len=part(cut-i,0,1)}
      {@const row=Math.floor((s[1]+45)/25)}
      {@const coated=ease(part(rub,row/3,(row+1)/3),0,.87)>((row%2?66-s[0]:s[0]+66)/132)}
      {#if len>0}<g transform="translate({s[0]} {s[1]})"><path d="M0 0q{4*len} {7*len} {13*len} {10*len}q{-4*len} {-6*len} {-13*len} {-10*len}Z" fill={coated?'#713924':'#8c463e'} stroke={coated?'#743923':'#9e5e4d'} stroke-width="1"/><path d="M0 2l{10*len} {8.4*len}" stroke={coated?'#d58958':'#e6b494'} stroke-width="1.1"/></g>{/if}
    {/each}
  </g>
{/snippet}
{#snippet rubPaste()}
  <path d="M-48 1q4 -7 19 -8q8 -5 20 -2q16 -5 31 0q19 -1 27 7q-2 7 -21 8q-20 5 -38 2q-29 1 -38 -7Z" fill="#b2492b" stroke="#963a25" stroke-width="1.1"/>
  <path d="M-37 0q13 -6 23 -4m5 7q13 -6 28 -4m7 4 9 -2" fill="none" stroke="#e29455" stroke-width="2.3"/>
  {#each pasteSpecks as s (s.i)}<path d="m-1 1 2 -1.6" transform="translate({65*s.x} {11*s.y})" stroke={s.i%3?'#e1a56d':'#677045'} stroke-width="1.2"/>{/each}
{/snippet}
{#snippet bulb()}
  <path d="M-3 -38l9 -2q-3 15 1 22q4 5 12 7q18 5 18 20q0 12 -11 18q-6 7 -16 5q-7 5 -15 0q-10 3 -16 -3q-13 -2 -15 -15q-2 -16 10 -23q14 -7 21 -11q5 -8 2 -18Z" fill="#ede0d1" stroke="#9f897c"/>
  <path d="M-2 -21q-4 12 -13 19q-12 11 -7 26M3 -17q-9 13 -10 26q-1 14 2 20M7 -14q12 11 12 22q0 12 -7 20m11 -35q13 13 6 25" fill="none" stroke="#c2aab0" stroke-width="2"/>
  <path d="M-10 31l-3 4m9 -3 -1 4m7 -4 2 4m3 -6 3 4" fill="none" stroke="#a58a69" stroke-width="1.4"/>
{/snippet}
{#snippet paper(side:number)}
  <path transform="scale({side} 1)" d="M-3 -32q1 10 -11 17q-15 6 -20 16q-6 17 4 25q-3 -12 5 -14l2 -9q2 -5 11 -7l1 -7q11 -9 8 -21Z" fill="#f7eee1" stroke="#c7b5a5" stroke-width="1.2"/>
{/snippet}
{#snippet garlicFace(cook=0)}
  <ellipse rx="34" ry="17" fill={`hsl(40 43% ${84-19*cook}%)`} stroke="#a48e74" stroke-width="1.4"/>
  {#each cloves as c (c.i)}
    {@const ang=c.i*Math.PI/4}
    <g transform="scale(1 .51) rotate({c.i*45}) translate(0 -17)"><path d="M0 -12q8 0 10 5q1 6 -4 13l-6 7q-7 -4 -10 -12q-4 -9 2 -12Z" fill={`hsl(45 62% ${90-18*cook+Math.sin(ang)*2}%)`} stroke="#b8a57c" stroke-width="1.4"/><path d="M-3 -6q-3 4 1 10" fill="none" stroke="#f8edc2" stroke-width="1.4"/></g>
  {/each}
  <ellipse rx="4.2" ry="2.4" fill="#b7a481" stroke="none"/>
{/snippet}
{#snippet pepper()}
  <path d="M-60 -3q6 -13 24 -13q14 -4 28 1q13 3 28 0q20 -5 37 2q7 3 6 9q-4 10 -20 13q-19 6 -36 2q-13 -3 -31 -1q-23 4 -36 -3q-5 -3 0 -10Z" fill="#bb4530" stroke="#8f3b2b" stroke-width="1.5"/>
  <path d="M-54 -5q13 -8 25 -6t29 2m16 -2q17 -6 32 -1m-43 18q12 4 26 -2" fill="none" stroke="#ee8553" stroke-width="2.6"/><path d="M-47 5q8 -3 16 -1m23 -6q12 4 18 2m27 -2 10 -3" fill="none" stroke="#8c382a" stroke-width="2"/>
{/snippet}
{#snippet pepperBit(i:number)}<g transform="rotate({i*31%58-29})"><path d="M-8 -2q3 -3 6 -2l7 -1 3 3 -3 4 -8 1 -5 -1Z" fill="#bd4830" stroke="#953e29" stroke-width=".9"/><path d="m-4 -1 5 -1 3 .6" fill="none" stroke="#f18a5c" stroke-width="1.3"/></g>{/snippet}
{#snippet aromatic(i:number,soft:number)}<g transform="scale(1 {1-.23*soft})">{#if i%2}<g transform="scale(1.05)">{@render carrotBit(i)}</g>{:else}<g opacity={1-.24*soft}>{@render onionDie()}</g>{/if}</g>{/snippet}
{#snippet pulse(i:number,roast=0)}
  {#if i%7===1 || i%7===3}<g transform="scale(.60 .52) rotate(24)">{@render olive()}</g>
  {:else if i%7===2 || i%7===4}{@render pepperBit(i)}
  {:else}<g transform="scale(.82 .8)">{@render gigante(i,1,.4*roast,roast)}</g>{/if}
{/snippet}
{#snippet broth(level:number,roast=0)}
  {#if level>0}<g transform="translate({12*(1-level)} 0) scale({Math.sqrt(level)})"><ellipse rx="80.6" ry="18.7" fill={`hsl(${38-12*roast} 60% ${64-20*roast}%)`} stroke="none"/><path d="M-67 -3q8 -3 16 -4m14 21q13 3 24 2m41 -28q14 .3 23 4" fill="none" stroke="#f3d9a8" stroke-width="1.8"/></g>{/if}
{/snippet}
{#snippet casserole(stock:number,roast=0)}
  {@render pan(0,0,'#8e7964')}
  <g transform="scale(.90 .94)">{@render oil(1)}</g>
  {@render broth(stock,roast)}
{/snippet}
{#snippet shreds(i:number,length:number,cook=1)}
  <path d="M{-length} 1l5 -3 -2 2 7 -3 5 .4 {length-4} -3 -4 3 6 -1 -6 4 -6 .3 -5 2 -5 -.4 -4 2Z" fill={`hsl(${20+i%3*2} ${39+i%4*3}% ${mix(54,37+i%4*5,cook)}%)`} stroke="#815438" stroke-width=".9"/>
  <path d="M{-length+4} 1q5 -2 9 -2l{length-7} -2" fill="none" stroke="#dfae7f" stroke-width="1.05"/>
{/snippet}
