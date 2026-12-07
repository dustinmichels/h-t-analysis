---
kicker: 42.4055° N, 71.1164° W — Housing Policy, Final Project
title: Housing + Transportation
subtitle: Making sense of an affordability indicator
byline: Dustin Michels · Tufts University · Fall 2026
# cover: /images/cover.jpg   # put images in public/images/
---

## Introduction

<div class="with-aside">

<figure class="aside">
  <img src="/images/seesaw-ht.gif" alt="A see-saw with a house labeled Housing on one end and a car labeled Transport on the other: as one rises, the other falls." width="320" height="320">
  <figcaption>The H+T see-saw.</figcaption>
</figure>

Housing and transportation costs represent a formidable dual burden for working families. The two are linked and often move in opposite directions, such that efforts to find relief in one area can easily translate to increased hardship in the other.

We see this on the individual level when a family moves further away from job centers in search of cheaper housing, incurring greater transportation costs that sometimes fully eclipse the savings. We also see it on the planning level, when policies that reduce transportation costs by making areas more walkable, bikeable, or transit-rich result in gentrification and soaring housing costs.

---

Twenty years ago, the problem was spelled out clearly by the Center for Neighborhood Technology (CNT) report ["A heavy load."](https://libraryarchives.metro.net/dpgtl/publications/heavy_load.pdf). They study showed how working families in 28 metropolitan areas frequently spend up to 50% of their income on housing + transporation (H+T). Unfortunately, as incomes have not kept up with the rising costs of housing and transportation, it seems the problem has only gotten worse since.

</div>

<figure class="cutout">
  <a href="https://libraryarchives.metro.net/dpgtl/publications/heavy_load.pdf">
    <img src="/images/heavy-load-man.png" alt="Illustration: a man strains to carry a house on his shoulders, a car balanced on the roof." width="473" height="868">
    <img src="/images/heavy-load-woman.png" alt="Illustration: a woman strains to carry a house on her shoulders, an SUV balanced on the roof." width="512" height="920">
  </a>
  <figcaption>From CNT's <em>A Heavy Load</em> (2006).</figcaption>
</figure>

<figure class="ht-chart">
  <div class="ht-scroll">
    <ol class="ht-bars">
      <li style="--i: 0; --h: 31; --t: 30" aria-label="Anchorage, AK*: housing 31%, transportation 30%, total 60%"><b>60%</b><span class="t">30%</span><span class="h">31%</span><small>Anchorage, AK*</small></li>
      <li style="--i: 1; --h: 29; --t: 32" aria-label="Atlanta, GA*: housing 29%, transportation 32%, total 61%"><b>61%</b><span class="t">32%</span><span class="h">29%</span><small>Atlanta, GA*</small></li>
      <li style="--i: 2; --h: 27; --t: 29" aria-label="Baltimore, MD†: housing 27%, transportation 29%, total 56%"><b>56%</b><span class="t">29%</span><span class="h">27%</span><small>Baltimore, MD†</small></li>
      <li style="--i: 3; --h: 29; --t: 30" aria-label="Boston, MA: housing 29%, transportation 30%, total 59%"><b>59%</b><span class="t">30%</span><span class="h">29%</span><small>Boston, MA</small></li>
      <li style="--i: 4; --h: 28; --t: 27" aria-label="Chicago, IL: housing 28%, transportation 27%, total 55%"><b>55%</b><span class="t">27%</span><span class="h">28%</span><small>Chicago, IL</small></li>
      <li style="--i: 5; --h: 24; --t: 32" aria-label="Cincinnati, OH: housing 24%, transportation 32%, total 56%"><b>56%</b><span class="t">32%</span><span class="h">24%</span><small>Cincinnati, OH</small></li>
      <li style="--i: 6; --h: 24; --t: 30" aria-label="Cleveland, OH: housing 24%, transportation 30%, total 55%"><b>55%</b><span class="t">30%</span><span class="h">24%</span><small>Cleveland, OH</small></li>
      <li style="--i: 7; --h: 26; --t: 31" aria-label="Dallas, TX: housing 26%, transportation 31%, total 57%"><b>57%</b><span class="t">31%</span><span class="h">26%</span><small>Dallas, TX</small></li>
      <li style="--i: 8; --h: 29; --t: 29" aria-label="Denver, CO: housing 29%, transportation 29%, total 59%"><b>59%</b><span class="t">29%</span><span class="h">29%</span><small>Denver, CO</small></li>
      <li style="--i: 9; --h: 24; --t: 31" aria-label="Detroit, MI: housing 24%, transportation 31%, total 56%"><b>56%</b><span class="t">31%</span><span class="h">24%</span><small>Detroit, MI</small></li>
      <li style="--i: 10; --h: 31; --t: 25" aria-label="Honolulu, HI*: housing 31%, transportation 25%, total 56%"><b>56%</b><span class="t">25%</span><span class="h">31%</span><small>Honolulu, HI*</small></li>
      <li style="--i: 11; --h: 24; --t: 31" aria-label="Houston, TX: housing 24%, transportation 31%, total 56%"><b>56%</b><span class="t">31%</span><span class="h">24%</span><small>Houston, TX</small></li>
      <li style="--i: 12; --h: 23; --t: 33" aria-label="Kansas City, MO-KS*: housing 23%, transportation 33%, total 56%"><b>56%</b><span class="t">33%</span><span class="h">23%</span><small>Kansas City, MO-KS*</small></li>
      <li style="--i: 13; --h: 32; --t: 27" aria-label="Los Angeles, CA: housing 32%, transportation 27%, total 59%"><b>59%</b><span class="t">27%</span><span class="h">32%</span><small>Los Angeles, CA</small></li>
      <li style="--i: 14; --h: 31; --t: 28" aria-label="Miami, FL: housing 31%, transportation 28%, total 59%"><b>59%</b><span class="t">28%</span><span class="h">31%</span><small>Miami, FL</small></li>
      <li style="--i: 15; --h: 25; --t: 30" aria-label="Milwaukee, WI: housing 25%, transportation 30%, total 55%"><b>55%</b><span class="t">30%</span><span class="h">25%</span><small>Milwaukee, WI</small></li>
      <li style="--i: 16; --h: 27; --t: 30" aria-label="Minneapolis, MN*: housing 27%, transportation 30%, total 57%"><b>57%</b><span class="t">30%</span><span class="h">27%</span><small>Minneapolis, MN*</small></li>
      <li style="--i: 17; --h: 32; --t: 24" aria-label="New York, NY: housing 32%, transportation 24%, total 56%"><b>56%</b><span class="t">24%</span><span class="h">32%</span><small>New York, NY</small></li>
      <li style="--i: 18; --h: 27; --t: 29" aria-label="Philadelphia, PA: housing 27%, transportation 29%, total 56%"><b>56%</b><span class="t">29%</span><span class="h">27%</span><small>Philadelphia, PA</small></li>
      <li style="--i: 19; --h: 27; --t: 30" aria-label="Phoenix, AZ*: housing 27%, transportation 30%, total 57%"><b>57%</b><span class="t">30%</span><span class="h">27%</span><small>Phoenix, AZ*</small></li>
      <li style="--i: 20; --h: 22; --t: 33" aria-label="Pittsburgh, PA*: housing 22%, transportation 33%, total 54%"><b>54%</b><span class="t">33%</span><span class="h">22%</span><small>Pittsburgh, PA*</small></li>
      <li style="--i: 21; --h: 28; --t: 31" aria-label="Portland, OR: housing 28%, transportation 31%, total 60%"><b>60%</b><span class="t">31%</span><span class="h">28%</span><small>Portland, OR</small></li>
      <li style="--i: 22; --h: 31; --t: 28" aria-label="San Diego, CA*: housing 31%, transportation 28%, total 59%"><b>59%</b><span class="t">28%</span><span class="h">31%</span><small>San Diego, CA*</small></li>
      <li style="--i: 23; --h: 35; --t: 27" aria-label="San Francisco, CA: housing 35%, transportation 27%, total 63%"><b>63%</b><span class="t">27%</span><span class="h">35%</span><small>San Francisco, CA</small></li>
      <li style="--i: 24; --h: 31; --t: 30" aria-label="Seattle, WA: housing 31%, transportation 30%, total 61%"><b>61%</b><span class="t">30%</span><span class="h">31%</span><small>Seattle, WA</small></li>
      <li style="--i: 25; --h: 23; --t: 32" aria-label="St. Louis, MO*: housing 23%, transportation 32%, total 55%"><b>55%</b><span class="t">32%</span><span class="h">23%</span><small>St. Louis, MO*</small></li>
      <li style="--i: 26; --h: 25; --t: 33" aria-label="Tampa, FL*: housing 25%, transportation 33%, total 58%"><b>58%</b><span class="t">33%</span><span class="h">25%</span><small>Tampa, FL*</small></li>
      <li style="--i: 27; --h: 32; --t: 28" aria-label="Washington, DC†: housing 32%, transportation 28%, total 60%"><b>60%</b><span class="t">28%</span><span class="h">32%</span><small>Washington, DC†</small></li>
      <li class="avg" style="--i: 28; --h: 28; --t: 30" aria-label="Average of metro areas: housing 28%, transportation 30%, total 57%"><b>57%</b><span class="t">30%</span><span class="h">28%</span><small>Average of metro areas</small></li>
    </ol>
  </div>
  <p class="ht-legend"><span class="t">Transportation</span><span class="h">Housing</span> share of income</p>
  <figcaption>
    Housing and transportation costs for working families (incomes $20,000–$50,000), 2006. Source: CNT,
    <cite>A Heavy Load</cite>. * Metropolitan Statistical Area; † Primary MSA; others Consolidated MSAs. Totals may not sum due to rounding.
  </figcaption>
</figure>

Write the story here in plain Markdown. Paragraphs, **bold**, _italics_, [links](https://example.com) and lists all render with the site's typography. Each `##` heading starts a numbered chapter.

> A blockquote becomes a pull quote — use it for the one line you want readers to remember.

## Where the money goes

An annotated diagram reads like a packet header: each field is a share of household income.

<figure class="bytes">
  <div class="bytes-row">
    <span style="--w: 34" data-label="Housing">34%</span>
    <span style="--w: 15" class="alt" data-label="Transport">15%</span>
    <span style="--w: 51" class="rest" data-label="Everything else">51%</span>
  </div>
  <div class="bytes-ruler"><span>0</span><span>25</span><span>50</span><span>75</span><span>100%</span></div>
  <figcaption>Typical Boston-area household budget. Widths set with <code>--w</code>.</figcaption>
</figure>

| Metro area | Housing | Transportation | H+T |
| ---------- | ------: | -------------: | --: |
| Boston     |     34% |            15% | 49% |
| Example    |     28% |            19% | 47% |

## Conclusion

Keep writing. The page is one continuous scroll.
