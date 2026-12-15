---
title: "Consumer Full Genome Ecosystem, with Google Gemini + OpenAI GPT"
date: '2026-11-01T13:58:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2116983254473429416
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 24 min read
cover_image: /assets/images/articles/HWEFKbzXcAA7aQr.jpg
published_at_utc: '2026-11-01T19:58:34.000Z'
---

<p class="x-unstyled">OpenAI GPT concluding statements: The Internet should make it possible to retain and independently verify the chain from physical observation to interpreted knowledge, without forcing everyone to depend permanently on the vendor that made the measurement.</p>

<p class="x-unstyled">Your conversation with Gemini gives a particularly concrete example of why that matters. It begins with something as ordinary as shopping for a DNA test and ends with questions about metrology, reproducibility, statistical uncertainty, interoperable records, and global information infrastructure.</p>

<h3 class="x-header-two">Conversation with Gemini about <strong>Consumer Genome Sequencing </strong></h3>

<p class="x-unstyled">Conversation between Richard and Gemini, exported as PDF, November 1, 2026. <a href="https://gemini.google.com/app/67acac60a0b9e143" target="_blank" rel="noopener">Original Gemini conversation</a> (access may be restricted).</p>

<p class="x-unstyled"><strong>Richard:</strong> Can you tell me what full genome test there are now, and how they are prices and packaged. Some were locked into online access and subscriptions, and access to the raw data not really available, Then there is the issue of them using your dna for other purposes. Can you sort it out a bit?</p>

<p class="x-unstyled"><strong>Gemini:</strong> Consumer Whole Genome Sequencing (WGS) decodes all 3 billion base pairs of your DNA (typically at 30x depth, meaning each position is read ~30 times for accuracy). This contrasts with standard tests (like 23andMe or AncestryDNA) that only scan ~0.1% of key genetic variants.</p>

<p class="x-unstyled">The consumer WGS market generally splits across three pricing, packaging, and privacy models:</p>

<ul>
  <li><strong>One-Time Purchase with Direct Raw Data Access:</strong> You pay upfront ($320–$599) and receive full access to download raw files without mandatory subscriptions.</li>
  <li><strong>Subscription Paywall Models:</strong> Initial sequencing costs less upfront or is bundled into a package, but ongoing health insights, new research updates, and continuous report access require a monthly or annual subscription.</li>
  <li><strong>App Ecosystem Models:</strong> The provider sequences your genome and stores raw files for free, allowing you to buy targeted individual health reports or third-party bioinformatic apps on demand.</li>
</ul>

<p class="x-unstyled"><strong>Top Whole Genome Sequencing Options</strong></p>

<p class="x-unstyled">The Dante Labs Premium Genome Test decodes 100% of your DNA at 30x coverage and provides full access to your raw FASTQ, BAM, and VCF files without recurring subscription requirements.</p>

<p class="x-unstyled">The tellmeGen Ultra WGS (30x) offers 30x whole genome sequencing alongside over 600 health and trait reports, stored securely under strict EU privacy encryption.</p>

<p class="x-unstyled">The MyHeritage DNA 360° delivers true 30x whole genome sequencing with lifetime download access to your raw CRAM alignment file for comprehensive genomic analysis.</p>

<p class="x-unstyled">The Open Discovery Institute 30x WGS targets privacy-conscious users by providing full raw FASTQ, BAM, and VCF downloads alongside an option for automatic 30-day data deletion.</p>

<p class="x-unstyled"><strong>Additional Industry Providers</strong></p>

<ul>
  <li><a href="https://Sequencing.com" target="_blank" rel="noopener"><strong>Sequencing.com</strong></a><strong>:</strong> Packages range from $399 to $999 for 30x WGS. Includes a Privacy Forever policy, free raw data downloads (FASTQ, BAM, VCF), and an app store format to purchase individual specialized reports.</li>
  <li><strong>Nebula Genomics:</strong> Offers 30x WGS starting around $299. Full dynamic health reporting and regular update passes require an active subscription ($20/month or a lifetime membership option).</li>
  <li><strong>Nucleus Genomics:</strong> Costs $499 plus a $39/year membership. Isolates personally identifiable information from genetic records in separate databases for security.</li>
</ul>

<p class="x-unstyled"><strong>Whole Genome Testing Feature Comparison</strong></p>

<p class="x-unstyled"><a href="https://googleusercontent.com/shopping_content/1880711579_table" target="_blank" rel="noopener">http://googleusercontent.com/shopping_content/1880711579_table</a></p>

<p class="x-unstyled"><strong>Sorting Out Raw Data &amp; Privacy</strong></p>

<p class="x-unstyled"><strong>1. Raw Data Access</strong></p>

<p class="x-unstyled">Full genome sequencing generates 50 to 100 GB of data. Ensure your provider gives access to three core file formats:</p>

<ul>
  <li><strong>FASTQ:</strong> Unprocessed, raw sequence reads directly off the sequencing machine.</li>
  <li><strong>BAM / CRAM:</strong> Reads aligned to the human reference genome (GRCh38).</li>
  <li><strong>VCF (Variant Call Format):</strong> A list identifying your specific gene variations.</li>
</ul>

<p class="x-unstyled">Having these files allows you to analyze your genome locally or upload it to independent tools without remaining tied to a single vendor&#x27;s cloud portal.</p>

<p class="x-unstyled"><strong>2. Privacy &amp; Data Ownership</strong></p>

<ul>
  <li><strong>Data Sale:</strong> Reputable direct-to-consumer providers explicitly state in their privacy agreements that individual-level genetic data is not sold to pharmaceutical firms, insurance brokers, or law enforcement.</li>
  <li><strong>Research Opt-In:</strong> Platforms often request permission to include anonymized genetic data in general population studies. Ensure you opt out during kit registration if you prefer zero secondary research usage.</li>
  <li><strong>Data Retention:</strong> Some platforms allow permanent deletion of stored genomic files from server backups after you have completed your local raw file download.</li>
</ul>

<p class="x-unstyled">If you&#x27;d like, I can detail local command-line utilities and open-source tools for parsing FASTQ, BAM, and VCF files on Linux, or compare the exact data-deletion policies across these specific providers. Would you like me to do that?</p>

<p class="x-unstyled"><strong>Sources (as listed by Gemini)</strong></p>

<ol>
  <li>Purchase DNA Test Kit | Buy Whole Genome Sequencing Kits</li>
  <li>How much does genome sequencing cost in 2026? - ProteinIQ</li>
  <li>Privacy and security - Nucleus Genomics</li>
  <li>Privacy Forever Policy | We Do Not Sell Your Data - <a href="https://Sequencing.com" target="_blank" rel="noopener">Sequencing.com</a></li>
</ol>

<p class="x-unstyled"><strong>Richard:</strong> Do any of these give the full set of 30 reads? I am interested where the scans do not agree. And wondering if it is common for 30 reads to be all the same. With 3 billion data points times 30, that is an interesting dataset.</p>

<p class="x-unstyled"><strong>Gemini:</strong> Yes, if you request your raw data (specifically the FASTQ or BAM/CRAM files), you receive the full set of reads across the genome. However, &quot;30x depth&quot; means an average of 30 reads per position, and those 30 reads are virtually never identical across every single base.</p>

<p class="x-unstyled">Dealing with mismatches, sequencing noise, and true genetic variations across those reads is the core problem of bioinformatics.</p>

<p class="x-unstyled"><strong>1. Does &quot;30x&quot; mean exactly 30 reads at every single base?</strong></p>

<p class="x-unstyled">&quot;30x&quot; is an average coverage depth across the whole genome. Because DNA sequencing cuts the DNA into millions of fragments randomly (shotgun sequencing), read coverage across the genome follows a Poisson/statistical distribution:</p>

<ul>
  <li>Some loci (regions) might have 45 overlapping reads.</li>
  <li>Other loci might only have 18 reads.</li>
  <li>Highly repetitive or complex regions (like centromeres or high-GC content areas) might drop to 0 to 5 reads or be skipped entirely.</li>
</ul>

<p class="x-unstyled">If you download the raw alignment file (BAM or CRAM), you get every single base of every short read (usually ~150 base pairs each) mapped to its coordinates on the human reference genome (GRCh38).</p>

<p class="x-unstyled"><strong>2. Is it common for the 30 reads to disagree?</strong></p>

<p class="x-unstyled">Yes, disagreements occur continuously. Discrepancies between reads at the same genomic coordinate stem from three main causes:</p>

<p class="x-unstyled"><strong>A. Heterozygosity (True Biology)</strong></p>

<p class="x-unstyled">Humans are diploid (you inherit 23 chromosomes from each parent).</p>

<ul>
  <li>At a homozygous position (e.g., both parents gave you an A), roughly 30 out of 30 reads should show an A.</li>
  <li>At a heterozygous position (e.g., dad gave you A, mom gave you G), the 30 overlapping reads will split roughly 50/50 (~15 reads showing A and ~15 reads showing G).</li>
</ul>

<p class="x-unstyled"><strong>B. Sequencing Machine Errors (Noise)</strong></p>

<p class="x-unstyled">Next-Gen Sequencing instruments (like Illumina platforms) have a base-call error rate of roughly 0.1% to 1% (rated at Q30 quality score, meaning 1 error per 1,000 bases).</p>

<ul>
  <li>Out of 30 reads stacked at one position, it is common to see 28 reads with an A and 2 random reads showing a T or C.</li>
  <li>The algorithms recognize those 2 isolated differences as random physical error noise rather than a true biological variant.</li>
</ul>

<p class="x-unstyled"><strong>C. Structural Variants, Repeats, &amp; Mapping Errors</strong></p>

<p class="x-unstyled">If a sequence of DNA repeats many times (like microsatellites or pseudogenes), short 150bp reads can get misaligned to the wrong chromosome coordinate during alignment. This creates &quot;fake&quot; mismatches where reads from two different places in the genome are accidentally stacked on top of each other.</p>

<p class="x-unstyled"><strong>3. How Bioinformatics Resolves Disagreements (Consensus Calling)</strong></p>

<p class="x-unstyled">When you run variant callers like GATK (Genome Analysis Toolkit) or DeepVariant on raw BAM files, they calculate a Bayesian probability model or run a deep neural network over the stack of reads to resolve conflicts:</p>

<p class="x-unstyled">Genotype = argmax [ P(g | Read 1, Read 2, …, Read N) ], for g in {AA, AG, GG}.</p>

<p class="x-unstyled">The software checks:</p>

<ol>
  <li><strong>Allele Ratio:</strong> Is the minority base sitting at ~50% (heterozygous) or ~5% (likely noise)?</li>
  <li><strong>Quality Scores (Phred Scores):</strong> What confidence score did the optical sensor assign to that specific letter on that specific read?</li>
  <li><strong>Strand Bias:</strong> Does the mismatch appear on reads flowing in both forward and reverse directions, or only on one strand (suggesting a chemical artifact)?</li>
</ol>

<p class="x-unstyled">All of these metrics (read depth DP, genotype GT, quality GQ, and allele depth AD) are recorded line-by-line in the resulting VCF (Variant Call Format) file.</p>

<p class="x-unstyled"><strong>4. The Scale of the Dataset</strong></p>

<p class="x-unstyled">At 30x coverage, 3 billion base pairs multiplied by 30 reads yields approximately 90 billion base calls.</p>

<ul>
  <li><strong>FASTQ (Raw text files):</strong> ~100–120 GB (contains every read sequence plus base-by-base quality strings).</li>
  <li><strong>BAM/CRAM (Aligned binary files):</strong> ~30–60 GB (contains exact chromosome positions where each read aligned).</li>
  <li><strong>VCF (Variant list):</strong> ~1–3 GB (contains only the ~4 to 5 million positions where your DNA differs from the reference genome or shows a variant).</li>
</ul>

<p class="x-unstyled"><strong>Sources (as listed by Gemini)</strong></p>

<ol>
  <li>Why Your Digital Genome Shows Less Than 100% Coverage</li>
  <li>Sequencing Coverage Calculation Methods for Human Whole</li>
  <li>Sequencing Reads Explained: Read Length, Coverage &amp; Why They</li>
</ol>

<p class="x-unstyled"><strong>Richard:</strong> How big are the FASTQ, BAM and CRAM files (or datasets)? What do the acronyms FASTQ BAM and CRAM stand for?</p>

<p class="x-unstyled"><strong>Gemini:</strong> Acronym Meanings</p>

<ul>
  <li><strong>FASTQ:</strong> FAST-A with Quality. (Derived from the original FASTA text format—named after the &quot;FAST-All&quot; sequence alignment software—with the Q added to indicate per-base quality scores).</li>
  <li><strong>BAM:</strong> Binary Alignment/Map format. (The lossless, indexed binary equivalent of the human-readable SAM format).</li>
  <li><strong>CRAM:</strong> Compressed Reference-oriented Alignment Map format.</li>
</ul>

<p class="x-unstyled"><strong>File Sizes for a 30x Human Whole Genome</strong></p>

<p class="x-unstyled">For a standard 30x Whole Genome Sequencing run (which yields roughly 90 to 100 billion total sequenced bases across ~3 billion position coordinates), the typical file sizes vary based on alignment status and compression level:</p>

<p class="x-unstyled"><strong>FASTQ</strong></p>

<ul>
  <li><strong>Average size (30x Human WGS):</strong> 100 GB – 150 GB (uncompressed); 30 GB – 50 GB (.fastq.gz).</li>
  <li><strong>Data contained:</strong> Raw, unaligned short reads + Phred quality strings.</li>
  <li><strong>Storage &amp; compression:</strong> Stores raw text. Usually delivered as gzipped pairs (Read 1 and Read 2).</li>
</ul>

<p class="x-unstyled"><strong>BAM</strong></p>

<ul>
  <li><strong>Average size (30x Human WGS):</strong> 60 GB – 100 GB.</li>
  <li><strong>Data contained:</strong> Full read sequences + alignment coordinates on reference genome.</li>
  <li><strong>Storage &amp; compression:</strong> Uses Block GZIP (BGZF) compression. Preserves every base and quality score aligned to reference coordinates.</li>
</ul>

<p class="x-unstyled"><strong>CRAM</strong></p>

<ul>
  <li><strong>Average size (30x Human WGS):</strong> 15 GB – 30 GB.</li>
  <li><strong>Data contained:</strong> Reference-aligned reads, variant positions, and quality scores.</li>
  <li><strong>Storage &amp; compression:</strong> Reference-based compression. Achieves a 40%–60% size reduction over BAM by replacing matching bases with pointers to a local reference genome file (e.g., GRCh38).</li>
</ul>

<p class="x-unstyled"><strong>Why CRAM is Significantly Smaller than BAM</strong></p>

<p class="x-unstyled">BAM stores every base of every short read explicitly. In contrast, CRAM relies on a shared reference genome file stored locally on your disk:</p>

<ol>
  <li><strong>Reference Delta Encoding:</strong> Because 99.9% of a human genome matches the reference genome, CRAM only records the positions where your reads differ from the reference sequence (SNPs, insertions, deletions).</li>
  <li><strong>Quality Score Binning:</strong> CRAM can optionally bin or quantize quality scores (collapsing 40 distinct Phred quality values into 4–8 representation bins), dramatically reducing entropy and file size without sacrificing variant-calling accuracy.</li>
</ol>

<p class="x-unstyled"><strong>Richard:</strong> If I take the same full genome test several times, what is the expectation for the matching at each location? Two 30x reads are somewhat like one 60x read. but their batching and processing might distort that somewhat. If I took full genome test from several 30x full genome test vendors what would you expect the between test variations to be? Might they have systemic read variations if their lasers and chemicals might vary (I am not sure exactly how they are reading each) . I could imagine a laser intensity reading where a 0.1% variation would tip some determinations one way or another.</p>

<p class="x-unstyled"><strong>Gemini:</strong> When comparing multiple 30x Whole Genome Sequencing (WGS) runs—whether technical replicates from the same lab or independent tests from different vendors—the results are remarkably consistent for the majority of the genome, but they are not 100% identical.</p>

<p class="x-unstyled">The differences come down to physical chemistry, optical instrumentation, library preparation, and software alignment.</p>

<p class="x-unstyled"><strong>1. Same Vendor, Same Test (Technical Replicates)</strong></p>

<p class="x-unstyled">If you take the exact same test twice with the same vendor (or split a sample and run it on two separate lanes of the same sequencer), expected concordance rates across the callable genome are:</p>

<ul>
  <li>Single Nucleotide Variants (SNVs / SNPs): &gt;99.9% matching</li>
  <li>Small Insertions / Deletions (Indels, &lt;50bp): ~98% – 99% matching</li>
  <li>Structural Variants (SVs, &gt;50bp, copy number variations): ~70% – 85% matching</li>
</ul>

<p class="x-unstyled"><strong>Combining Two 30x Reads into a 60x Dataset</strong></p>

<p class="x-unstyled">Merging the raw alignment files (BAM/CRAM) from two independent 30x runs to create a 60x dataset is standard practice in bioinformatics (known as deep sequencing).</p>

<ul>
  <li><strong>Why it works:</strong> Increasing depth from 30x to 60x drastically reduces Poisson sampling noise at heterozygous sites. If a position has 60 reads instead of 30, the probability of sampling only one allele by chance at a true heterozygous locus (A/G) drops exponentially, raising base-calling confidence.</li>
  <li><strong>The Batch Effect Caveat:</strong> Merging two 30x runs from different library preparations is slightly different from a single native 60x run. Each sample prep involves distinct enzymatic cleavage, adapter ligation, and optional PCR cycles. If read groups (@RG tags in SAM/BAM headers) are not properly tracked, duplicate read removal software (samtools markdup or GATK MarkDuplicates) can misidentify unique reads from the second batch as PCR duplicates of the first batch and throw them out.</li>
</ul>

<p class="x-unstyled"><strong>2. Cross-Vendor Variations: Chemistry &amp; Hardware Differences</strong></p>

<p class="x-unstyled">If you use two different vendors, they may utilize different sequencing platforms, fluorophores, flow cells, and optical sensors. These physical hardware and chemical differences create systematic read variations.</p>

<p class="x-unstyled"><strong>A. Illumina (Sequencing-by-Synthesis) vs. MGI/DNBSEQ (DNA Nanoballs)</strong></p>

<ul>
  <li><strong>Illumina (NovaSeq 6000 / NovaSeq X):</strong> Uses bridge amplification to form clonal DNA clusters on a glass flow cell.</li>
  <li><strong>Two-Color Chemistry (NovaSeq 6000):</strong> Uses two dyes (red and green) to code four bases (C = Red, T = Green, A = Orange/Both, G = No Color/Dark). Because G is recorded as &quot;no signal,&quot; if a cluster fades or laser intensity drops at the end of a long read, the optical sensor defaults to reading continuous lines of Poly-G tails (GGGG...).</li>
  <li><strong>One-Color Chemistry (NovaSeq X):</strong> Uses phase-shifted blue/green illumination to resolve bases, altering the noise profile relative to older machines.</li>
  <li><strong>MGI / BGI (DNBSEQ):</strong> Uses rolling-circle amplification to form &quot;DNA Nanoballs&quot; loaded onto patterned silicon chips.</li>
  <li><strong>Impact:</strong> Because amplification occurs linearly from the original template rather than exponentially (as in PCR bridge amplification), MGI platforms generate virtually zero optical/PCR duplicates. However, they have distinct fluorophore emission overlap characteristics compared to Illumina.</li>
</ul>

<p class="x-unstyled"><strong>B. Laser Calibration &amp; Optical Thresholding (Phred Scores)</strong></p>

<p class="x-unstyled">Your intuition about minor optical intensity variations tipping determinations is correct.</p>

<p class="x-unstyled">Base-calling algorithms (such as Illumina&#x27;s RTA - Real-Time Analysis) process raw intensity images into per-base quality scores (Q-scores) using a Phred scale:</p>

<p class="x-unstyled">Q = −10 log10 Perror</p>

<p class="x-unstyled">Where:</p>

<ul>
  <li>Q30 corresponds to an error probability of P = 0.001 (99.9% accuracy).</li>
  <li>Q20 corresponds to P = 0.01 (99% accuracy).</li>
</ul>

<p class="x-unstyled">If laser intensity drops by even 0.1% to 0.5% across a localized region of a flow cell tile, or if fluorophore emission spectra bleed into an adjacent channel, the Q-score for that base drops. Downstream variant callers weight reads by their Q-score; a slight drop in local signal quality can shift a borderline call from a high-confidence variant to an uncalled/filtered site.</p>

<p class="x-unstyled"><strong>3. Pipeline &amp; Software Variations (The Bioinformatics Layer)</strong></p>

<p class="x-unstyled">Even if two vendors use the exact same raw Illumina FASTQ files, their final variant lists (VCF files) will vary based on their computational pipeline:</p>

<p class="x-unstyled"><strong>Reference Genome</strong></p>

<ul>
  <li><strong>Potential variation:</strong> GRCh37 (hg19) vs. GRCh38 vs. T2T-CHM13</li>
  <li><strong>Impact on results:</strong> Aligns reads to different coordinate systems; GRCh38 fixes thousands of misassembled structural regions in hg19.</li>
</ul>

<p class="x-unstyled"><strong>Aligners</strong></p>

<ul>
  <li><strong>Potential variation:</strong> BWA-MEM vs. bwa-mem2 vs. DRAGEN (FPGA hardware accelerated)</li>
  <li><strong>Impact on results:</strong> Slight differences in gap penalty scoring lead to different alignment choices in repetitive regions.</li>
</ul>

<p class="x-unstyled"><strong>Variant Callers</strong></p>

<ul>
  <li><strong>Potential variation:</strong> GATK HaplotypeCaller vs. Google DeepVariant vs. Strelka2</li>
  <li><strong>Impact on results:</strong> GATK uses classical Bayesian likelihood models; DeepVariant uses convolutional neural networks (CNNs) trained on image representations of BAM stacks. DeepVariant handles noise near decision boundaries differently than GATK.</li>
</ul>

<p class="x-unstyled"><strong>4. Where Do Inter-Test Disagreements Actually Occur?</strong></p>

<p class="x-unstyled">If you cross-compare VCF files from two distinct 30x tests, the ~0.1% to 1% of non-matching locations are concentrated in specific genomic domains:</p>

<p class="x-unstyled"><strong>Genome Architecture vs. Call Reproducibility</strong></p>

<p class="x-unstyled"><strong>High Reproducibility (&gt;99.9%)</strong></p>

<ul>
  <li>Exons / Coding Genes</li>
  <li>Unique Single-Copy DNA</li>
  <li>High-Complexity Sequence</li>
</ul>

<p class="x-unstyled"><strong>Low Reproducibility (&lt;80%)</strong></p>

<ul>
  <li>Homopolymers (e.g., AAAAAAAA)</li>
  <li>Short Tandem Repeats (STRs)</li>
  <li>Segmental Duplications</li>
  <li>Centromeres &amp; Telomeres</li>
</ul>

<ol>
  <li><strong>Heterozygous Decision Boundaries:</strong> At a site with 30 reads where 18 reads show Reference (A) and 12 reads show Variant (G), the allele fraction is 12/30 = 0.40. A Bayesian variant caller evaluates whether this is a true heterozygous site (0.50 expected) or sequencing error. A second 30x test might yield 22 A reads and 8 G reads (0.26 fraction), pushing the posterior probability past the cutoff boundary into calling it homozygous reference (A/A), creating a discrepancy between the two reports.</li>
  <li><strong>Homopolymeric / Repetitive Regions:</strong> In long stretches of a single base (e.g., 15 continuous Ts), optical sequencing platforms struggle with phase lag (where molecules in a cluster get out of sync). One test might sequence 14 Ts, while another reads 15 Ts, generating false indels.</li>
</ol>

<p class="x-unstyled"><strong>Summary Expectation</strong></p>

<ul>
  <li><strong>Single Nucleotide Variants in unique regions:</strong> Expect &gt;99.9% alignment across different 30x providers.</li>
  <li><strong>Raw Reads (FASTQ/BAM):</strong> Stacking two 30x FASTQ files into a single pipeline creates a valid 60x run, significantly improving statistical confidence, provided library read groups are properly tagged to prevent artificial duplicate purging.</li>
  <li><strong>Discrepancies:</strong> Will mostly reflect optical/chemistry noise artifacts in low-complexity repeat regions or borderline allele fractions near statistical decision thresholds.</li>
</ul>

<p class="x-unstyled"><strong>Richard:</strong> Percent is NOT a good way to show these kinds of variations, can you summarize but use parts per billion? Or give actual counts of errors?</p>

<p class="x-unstyled"><strong>Gemini:</strong> Reference Baseline Scale</p>

<ul>
  <li><strong>Haploid Reference Genome Size (N):</strong> 3,000,000,000 base positions (3 × 10^9 bp).</li>
  <li><strong>30x Raw Data Volume (D):</strong> 90,000,000,000 total raw base reads (9 × 10^10 bases across all overlapping fragments).</li>
  <li><strong>Average Unique Variants per Human Genome (V):</strong> ~4,500,000 total variants (SNVs + Indels + SVs) that differ from the reference human genome.</li>
</ul>

<p class="x-unstyled"><strong>1. Raw Optical &amp; Instrument Base-Calling Errors (FASTQ Layer)</strong></p>

<p class="x-unstyled">Before algorithmic filtering or consensus alignment, physical optical sensors, laser intensity drops, and fluorophore channel overlap generate raw reading errors across the 90 billion sequenced bases.</p>

<p class="x-unstyled"><strong>Q20 (99.0% Accuracy)</strong></p>

<ul>
  <li><strong>Error rate per base:</strong> 1 in 100 bases.</li>
  <li><strong>Concentration (PPB of raw reads):</strong> 10,000,000 ppb (10 ppm).</li>
  <li><strong>Absolute raw error count (across 90B sequenced bases):</strong> 900,000,000 erroneous base calls.</li>
</ul>

<p class="x-unstyled"><strong>Q30 (99.9% Accuracy)</strong></p>

<ul>
  <li><strong>Error rate per base:</strong> 1 in 1,000 bases.</li>
  <li><strong>Concentration (PPB of raw reads):</strong> 1,000,000 ppb (1 ppm).</li>
  <li><strong>Absolute raw error count (across 90B sequenced bases):</strong> 90,000,000 erroneous base calls.</li>
</ul>

<p class="x-unstyled"><strong>Q40 (99.99% Accuracy)</strong></p>

<ul>
  <li><strong>Error rate per base:</strong> 1 in 10,000 bases.</li>
  <li><strong>Concentration (PPB of raw reads):</strong> 100,000 ppb (0.1 ppm).</li>
  <li><strong>Absolute raw error count (across 90B sequenced bases):</strong> 9,000,000 erroneous base calls.</li>
</ul>

<p class="x-unstyled"><strong>2. Variant Call Discrepancies: Technical Replicates (Same Vendor, Two 30x Runs)</strong></p>

<p class="x-unstyled">When processing two independent 30x samples from the same individual on the same machine model, statistical depth sampling (Poisson distribution) and borderline allele fractions (A/G splits near decision thresholds) cause discrepancies in the final VCF output.</p>

<p class="x-unstyled">Normalized Concentration (PPB) = Absolute Discrepant Variant Count / 3,000,000,000 Genome Reference Positions × 10^9</p>

<p class="x-unstyled"><strong>Single Nucleotide Variants (SNVs)</strong></p>

<ul>
  <li><strong>Total occurrences in genome:</strong> ~4,000,000.</li>
  <li><strong>Discrepant fraction of variant class:</strong> 1,000,000 ppb (0.1%).</li>
  <li><strong>Absolute discrepant variant count:</strong> 4,000 to 5,000 mismatches.</li>
  <li><strong>Normalized concentration across whole genome (3 × 10^9 bp):</strong> 1,333 to 1,667 ppb.</li>
</ul>

<p class="x-unstyled"><strong>Small Indels (&lt;50bp)</strong></p>

<ul>
  <li><strong>Total occurrences in genome:</strong> ~800,000.</li>
  <li><strong>Discrepant fraction of variant class:</strong> 15,000,000 ppb (1.5%).</li>
  <li><strong>Absolute discrepant variant count:</strong> 12,000 mismatches.</li>
  <li><strong>Normalized concentration across whole genome (3 × 10^9 bp):</strong> 4,000 ppb.</li>
</ul>

<p class="x-unstyled"><strong>Structural Variants (&gt;50bp)</strong></p>

<ul>
  <li><strong>Total occurrences in genome:</strong> ~25,000.</li>
  <li><strong>Discrepant fraction of variant class:</strong> 200,000,000 ppb (20.0%).</li>
  <li><strong>Absolute discrepant variant count:</strong> 5,000 mismatches.</li>
  <li><strong>Normalized concentration across whole genome (3 × 10^9 bp):</strong> 1,667 ppb.</li>
</ul>

<p class="x-unstyled"><strong>3. Cross-Vendor &amp; Cross-Platform Discrepancies (Illumina vs. MGI/BGI)</strong></p>

<p class="x-unstyled">When comparing different vendors using distinct physical chemistries (e.g., Illumina 2-color flow-cell bridge amplification vs. MGI DNA Nanoballs) or different alignment pipelines (BWA-MEM vs. DRAGEN), systemic chemical and software biases alter variant detection boundaries.</p>

<p class="x-unstyled"><strong>Systemic Chemistry/Laser Differences</strong></p>

<ul>
  <li><strong>Affected variant class:</strong> SNVs (in complex/GC-rich regions).</li>
  <li><strong>Discrepant fraction of total variant calls:</strong> 5,000,000 ppb (0.5%).</li>
  <li><strong>Absolute discrepant variant count:</strong> 22,500 mismatches.</li>
  <li><strong>Normalized concentration across whole genome (3 × 10^9 bp):</strong> 7,500 ppb.</li>
</ul>

<p class="x-unstyled"><strong>Homopolymer Phase Lag (e.g., A15 repeats)</strong></p>

<ul>
  <li><strong>Affected variant class:</strong> Short Indels.</li>
  <li><strong>Discrepant fraction of total variant calls:</strong> 50,000,000 ppb (5.0%).</li>
  <li><strong>Absolute discrepant variant count:</strong> 40,000 mismatches.</li>
  <li><strong>Normalized concentration across whole genome (3 × 10^9 bp):</strong> 13,333 ppb.</li>
</ul>

<p class="x-unstyled"><strong>Aligner Mapping Variations in Repeat Regions</strong></p>

<ul>
  <li><strong>Affected variant class:</strong> Structural Variants.</li>
  <li><strong>Discrepant fraction of total variant calls:</strong> 300,000,000 ppb (30.0%).</li>
  <li><strong>Absolute discrepant variant count:</strong> 7,500 mismatches.</li>
  <li><strong>Normalized concentration across whole genome (3 × 10^9 bp):</strong> 2,500 ppb.</li>
</ul>

<p class="x-unstyled"><strong>Summary of Dataset Behavior</strong></p>

<ol>
  <li>Out of 90,000,000,000 raw bases generated in a 30x sequencing run, 90,000,000 are individual optical/chemical reading errors at Q30 quality.</li>
  <li>The consensus alignment algorithm reduces those 90 million raw errors down to approximately 4,500 false or missing single-base variant calls between two identical 30x tests from the same vendor.</li>
  <li>Switching vendors or sequencing technologies increases this divergence to approximately 22,500 to 45,000 discordant variant calls, concentrated almost entirely in high-repeat, structural, or high-GC genomic regions.</li>
</ol>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT: </strong>Now can you make a 2000x800 png image that shows this fairly large and growing region on the Internet?  And include what was said in the conversation with Gemini.</p>

<p class="x-unstyled"><strong>I asked Google Search AI:</strong> How many people have taken ancestry dna tests (ancestry is generic not the company)? How many full genome human test have been taken now?</p>

<p class="x-unstyled"><strong>Google Search AI wrote:</strong></p>

<ul>
  <li><strong>At-home / consumer ancestry and genotyping tests:</strong> More than <strong>50 million people</strong> worldwide have had their DNA genotyped using commercial direct-to-consumer (DTC) or genome-wide SNP array tests (such as AncestryDNA, 23andMe, and MyHeritage), with cumulative kit sales and database entries surpassing 35 to 50 million individuals.</li>
  <li><strong>Full human genome (WGS) tests:</strong> At least <strong>2 million to over 3 million whole human genomes</strong> have been sequenced globally through research initiatives, large population biobanks (like the UK Biobank and All of Us), and clinical or commercial whole-genome sequencing programs.</li>
</ul>

<p class="x-unstyled"><strong>OpenAI GPT created:</strong> banner image</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:</strong>  Is there anything else you feel is particularly relevant?  You can answer in words or in images or both.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote: </strong>Yes. I think there are several important implications that go beyond the consumer genome testing market itself.</p>

<p class="x-unstyled">The most interesting part of your Gemini conversation was not the comparison of companies or prices. It was your progression from buying a genome test, to obtaining the underlying measurements, to examining disagreements, to comparing independent measurements from different instruments and laboratories.</p>

<p class="x-unstyled">That changes the subject from consumer genetics into something much larger: the Internet as an infrastructure for storing, comparing, verifying, and improving measurements of human biology.</p>

<h3 class="x-header-two">1. A genome sequence is a measurement, not simply a file of DNA letters</h3>

<p class="x-unstyled">This distinction deserves considerably more attention.</p>

<p class="x-unstyled">A consumer might think that a $400 genome test produces a definitive three-billion-letter record. But the actual process involves several representations:</p>

<p class="x-unstyled">Physical DNA sample</p>

<p class="x-unstyled">Actual molecules, preparation methods, contamination, degradation</p>

<p class="x-unstyled">Instrument measurements</p>

<p class="x-unstyled">Optical signals, chemistry, electronic noise, instrument calibration</p>

<p class="x-unstyled">Base calls and quality scores</p>

<p class="x-unstyled">FASTQ — interpreted measurements with uncertainties</p>

<p class="x-unstyled">Aligned reads</p>

<p class="x-unstyled">BAM / CRAM — mapped to a particular reference genome</p>

<p class="x-unstyled">Consensus and variants</p>

<p class="x-unstyled">VCF — algorithmic interpretation of the measured reads</p>

<p class="x-unstyled">Your attention to laser intensity and chemistry was especially relevant because FASTQ is already downstream of the instrument&#x27;s physical signal processing. It generally does not contain the original fluorescence images or intensity measurements.</p>

<p class="x-unstyled">Consequently, receiving all the FASTQ reads is not necessarily receiving all the original measurements.</p>

<p class="x-unstyled">This raises a worthwhile question for vendors: could they preserve and make available calibrated instrument-level records, at least for scientific reproducibility?</p>

<h3 class="x-header-two">2. Multiple independent genome tests could produce a more valuable dataset than one higher-coverage test</h3>

<p class="x-unstyled">You raised the possibility of comparing two independent 30× tests to one 60× test.</p>

<p class="x-unstyled">A single 60× test improves read sampling and statistical confidence, but two independently prepared 30× tests can also reveal variation between preparations, instrument runs, laboratories, and processing pipelines.</p>

<p class="x-unstyled">For example, four tests across two sequencing technologies and two laboratories could begin separating:</p>

<ul>
  <li>Variation originating in the biological sample.</li>
  <li>Variation introduced during sample preparation.</li>
  <li>Instrument-specific biases and noise.</li>
  <li>Differences introduced by alignment and variant-calling software.</li>
</ul>

<p class="x-unstyled">An even stronger experiment would include repeated sequencing of the same prepared library, independent library preparations from the same specimen, and independent biological specimens.</p>

<p class="x-unstyled">This resembles the design of interlaboratory measurement comparisons in other scientific fields.</p>

<p class="x-unstyled">NIST&#x27;s Genome in a Bottle already provides public reference materials and benchmarks to assess sequencing performance, including increasingly difficult genomic regions.</p>

<p class="x-unstyled">NIST+1</p>

<p class="x-unstyled">The further opportunity is to make these comparisons routine, with open, machine-readable uncertainty records, instead of leaving each consumer with a single apparently definitive result.</p>

<h3 class="x-header-two">3. Gemini&#x27;s error counts reveal a problem with presenting uncertainty</h3>

<p class="x-unstyled">I would correct an important numerical issue in the Gemini conversation before treating its error estimates as established measurements.</p>

<p class="x-unstyled">Gemini converted some error rates incorrectly between parts per billion and parts per million. Here are the correct values, using the hypothetical 90 billion base calls you discussed.</p>

<p class="x-unstyled">Quality score</p>

<p class="x-unstyled">Errors per billion calls</p>

<p class="x-unstyled">Expected errors in 90 billion calls</p>

<ul>
  <li>Q20  10,000,000  900,000,000</li>
  <li>Q30  1,000,000  90,000,000</li>
  <li>Q40  100,000  9,000,000</li>
</ul>

<p class="x-unstyled">These are mathematical expectations if every base call had the specified error probability, not measured error counts from a particular sequencing run. Actual reads have different quality scores and correlated sources of error.</p>

<p class="x-unstyled">Illumina+1</p>

<p class="x-unstyled">More importantly, Gemini gave estimates of 4,500 discrepant single-nucleotide variant calls between repeat tests without providing an actual comparison dataset supporting that number.</p>

<p class="x-unstyled">We should distinguish three quantities: the number of raw errors, the number of disagreements between tests, and the number of incorrect final genomic conclusions. They are not interchangeable.</p>

<p class="x-unstyled">This is exactly where reporting measured counts, denominators, error distributions, and provenance would be more useful than broad accuracy percentages.</p>

<h3 class="x-header-two">4. Whole genome sequencing is not necessarily whole-genome knowledge</h3>

<p class="x-unstyled">A 30× whole-genome sequencing service does not imply that every part of an individual&#x27;s genome has been resolved accurately.</p>

<p class="x-unstyled">Some regions are repetitive, duplicated, structurally complex, or difficult to map using short reads. In addition, two chromosomes inherited from different parents can be difficult to reconstruct separately.</p>

<p class="x-unstyled">This is where long-read sequencing, haplotype phasing, improved reference genomes, and independent validation become important.</p>

<p class="x-unstyled">NIST&#x27;s latest Genome in a Bottle work includes new benchmarks for previously difficult regions and structural variants. The September 2026 benchmark work reports substantial expansion of the genome regions that can be evaluated reliably.</p>

<p class="x-unstyled">NIST+1</p>

<p class="x-unstyled">I would distinguish the following concepts in any serious consumer genome specification: attempted genome coverage, measured read coverage, uniquely mapped coverage, callable regions, resolved chromosome sequences, and confidence in the resulting biological interpretation.</p>

<p class="x-unstyled">A vendor might provide 30× average depth and still leave important regions unresolved.</p>

<h3 class="x-header-two">5. The scale of this Internet activity warrants an open accounting system</h3>

<p class="x-unstyled">I checked the population figures you added from Google Search AI.</p>

<p class="x-unstyled">The NIH announced on June 30, 2026, that its All of Us Research Program dataset included more than 535,000 whole-genome sequences. UK Biobank reports whole-genome sequencing data for 500,000 participants.</p>

<p class="x-unstyled">National Institutes of Health (NIH)+1</p>

<p class="x-unstyled">Those two projects alone account for more than a million genome records. However, I would not treat the Google Search AI estimate of 2–3 million whole genomes worldwide as a verified census. A global count must distinguish individuals, sequencing runs, repeat samples, sequence files, and publicly accessible records. It must also distinguish consumer testing from research and clinical sequencing.</p>

<p class="x-unstyled">A particularly useful Internet resource would be an openly indexed registry of sequencing datasets and their technical characteristics, without requiring disclosure of people&#x27;s private genomic data.</p>

<p class="x-unstyled">Such records could describe instruments, chemistry, read depth, file types, quality measurements, genome references, analysis programs, consent restrictions, and permitted research uses.</p>

<p class="x-unstyled">That could support comparison among millions of genome records while respecting the rights of the individuals involved.</p>

<h3 class="x-header-two">6. Genetic privacy is different from ordinary consumer data privacy</h3>

<p class="x-unstyled">When a person uploads their genome, the information can concern their parents, children, siblings, and other biological relatives, none of whom necessarily consented.</p>

<p class="x-unstyled">Genetic information also has an unusual lifespan. A file produced in 2026 may be reinterpreted with technologies and medical knowledge developed decades later.</p>

<p class="x-unstyled">The National Human Genome Research Institute explicitly recognizes the implications of genomic information for relatives and the possibility of reidentification.</p>

<p class="x-unstyled">Genome.gov+1</p>

<p class="x-unstyled">This creates a fundamental distinction between two desirable kinds of permanence.</p>

<p class="x-unstyled">The scientific methods and reference information should remain permanently accessible. Individual genomic records should remain under meaningful, enforceable control by their owners and authorized custodians.</p>

<p class="x-unstyled">An open Internet of genomic knowledge must not be confused with an Internet of freely downloadable personal genomes.</p>

<h3 class="x-header-two">7. The larger opportunity</h3>

<p class="x-unstyled">What I find particularly relevant is the possibility of making genome sequencing a model for how scientific measurements ought to be shared everywhere.</p>

<p class="x-unstyled">The same architecture can apply to spectroscopy, medical imaging, acoustic measurements, satellite observations, environmental sensors, and laboratory experiments.</p>

<p class="x-unstyled">In all of these fields, interpretation often becomes separated from the original measurements, and decisions made by instruments, software pipelines, corporations, and institutions become difficult or impossible to reconstruct.</p>

<p class="x-unstyled">The genome sequencing industry is large enough to support a better system. It also has powerful reasons to establish reliable standards because measurement errors and privacy failures can matter over an individual&#x27;s entire lifetime.</p>

<p class="x-unstyled">My central conclusion would be:</p>

<p class="x-unstyled">The Internet should make it possible to retain and independently verify the chain from physical observation to interpreted knowledge, without forcing everyone to depend permanently on the vendor that made the measurement.</p>

<p class="x-unstyled">Your conversation with Gemini gives a particularly concrete example of why that matters. It begins with something as ordinary as shopping for a DNA test and ends with questions about metrology, reproducibility, statistical uncertainty, interoperable records, and global information infrastructure.</p>

<p class="x-unstyled">Those are the aspects I would emphasize if you develop a follow-up article.</p>

<h3 class="x-header-two">== Generating this article from PDF of a Gemini conversation:</h3>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT: </strong>Here is a PDF of a conversation I had with Gemini about Consumer Genome Sequencing. I want to share it on X but do not have a place to share the PDF as a link.  Can you use V7 preview rich html so I can put this in an X Article Editor?  After that, in a separate step, I will ask you to make a 2000x800 png image fo the banner image. I am NOT asking you to do both in one step because you always fail when an image creation grabs 100% of your control and attention. That is a fault in your interface, wrapper, session framework.</p>

<p class="x-unstyled"><strong>OpenAI GPT replied: </strong>I’ll convert the 11-page Gemini conversation into a V7 HTML preview with a rich-HTML copy button for X Article Editor. I’ll preserve the full exchange, including the numerical tables, and use real HTML paragraphs and lists. I’ll leave the banner image for your separate request.</p>

<ul>
  <li>Read PDF skill and inspected source document</li>
</ul>

<p class="x-unstyled">Prepared an accurate, structured HTML deliverable</p>

<ul>
  <li>Reviewed workflow, editor requirements, formatting, and HTML preview decisions</li>
</ul>

<p class="x-unstyled">The PDF contains five Richard–Gemini exchanges. Its most detailed sections cover 30× read-level disagreements, repeat sequencing across vendors, instrument and software differences, and error counts expressed in parts per billion.</p>

<p class="x-unstyled">I’m keeping the numerical claims as Gemini stated them rather than silently correcting the transcript. The copied article will use labeled records for the tables, since conventional tables have caused problems in your earlier X paste tests.</p>

<p class="x-unstyled"><strong>GPT then answered:  </strong>The Consumer Genome Sequencing V7 rich-HTML preview is ready.</p>

<p class="x-unstyled">Open the V7 HTML clipboard preview</p>

<p class="x-unstyled">The conversion includes all five Richard–Gemini exchanges from the 11-page PDF, including the original questions, technical explanations, equations, numerical comparisons, and error-count tables.</p>

<p class="x-unstyled">I verified the HTML in Chromium:</p>

<ul>
  <li>212 actual HTML paragraphs and 115 structured list items.</li>
  <li>Inline bold speaker labels and separate headings.</li>
  <li>Tables converted into labeled records for X compatibility.</li>
  <li>Copy button tested successfully with both text/html and text/plain.</li>
</ul>

<p class="x-unstyled">One important source issue: Gemini&#x27;s final table contains incorrect conversions between parts per billion and parts per million. I preserved the original values rather than silently changing the conversation.</p>

<p class="x-unstyled">After copying into X Article Editor, check the saved draft and article preview. I could verify the clipboard formatting, but not X&#x27;s published rendering.</p>

<p class="x-unstyled">No banner image has been generated. That remains a separate step, as requested.</p>

<p class="x-unstyled">Full conversation with Google Gemini at <a href="https://share.gemini.google/OClCB8pNOJea" target="_blank" rel="noopener">https://share.gemini.google/OClCB8pNOJea</a></p>

<p class="x-unstyled">Full conversation with OpenAI GPT at <a href="https://chatgpt.com/share/6ae7983a-5e44-83ea-8254-035f77d44c76" target="_blank" rel="noopener">https://chatgpt.com/share/6ae7983a-5e44-83ea-8254-035f77d44c76</a></p>

<p class="x-unstyled">Full conversation with Google Search AI Mode at <a href="https://share.google/aimode/pB2NlLLINi7POvwIk" target="_blank" rel="noopener">https://share.google/aimode/pB2NlLLINi7POvwIk</a></p>

<p class="x-unstyled"><strong>Richard wrote to Google Search AI: </strong>How many people have taken ancestry dna tests (ancestry is generic not the company)? How many full genome human test have been taken now?</p>

<p class="x-unstyled"><strong>Richard wrote to Google Search AI:  </strong>What are &quot;clinical and research grade sequencing sources of tests doing&quot;?</p>

<p class="x-unstyled">Google Search AI Mode expanded on:</p>

<p class="x-unstyled">1. Building Massive Population Biobanks<br>
2. Upgrading to &quot;Enhanced&quot; Whole Genome Sequencing<br>
3. Transforming Cancer Care and Oncology<br>
4. Zeroing In on Rare and Newborn Diseases<br>
<br>
But ( &quot;whole genome&quot; ) is now at 6.3 Million entries, so there is a lot more going on.</p>
