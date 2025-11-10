# This is our first "mini-project" script.
# It reads a sample FASTQ file and performs a simple Quality Control (QC) check.

# --- Sample Data ---
# In a real project, we'd read this from a huge file.
# For our first step, we'll just put a tiny sample here as a string.
# This sample has two "reads" (i.e., two 4-line blocks).
SAMPLE_FASTQ_DATA = """
@SEQ_ID_1
GATTTGGGGTTCAAAGCAGTATCGATCAAATAGTAAATCCATTTGTTCAACTCACAGTTT
+
!''*((((***+))%%%++)(%%%%).1***-+*''))**55CCF>>>>>>CCCCCCC10
@SEQ_ID_2
GATTGGGGTTCAAAGCAGTATCGATCAAATAGTAAATCCATTTGTTCAACTCACAGTTT
+
!''*((((***+))%%%++)(%%%%).1***-+*''))**55CCF>>>>>>CCCCCCC65
"""

def calculate_average_quality(fastq_data):
    """
    Parses FASTQ data and calculates the average quality score.
    """
    lines = fastq_data.strip().split('\n')
    
    total_score = 0
    total_bases = 0
    
    # We loop in "chunks" of 4 lines at a time
    for i in range(0, len(lines), 4):
        # The 4th line in the block (index i + 3) is the quality line
        quality_line = lines[i + 3]
        
        # Now, we process each character in that quality line
        for char in quality_line:
            # The "Phred+33" score is a standard.
            # We convert the ASCII character to its number, then subtract 33
            # to get the actual quality score.
            # e.g., '!' is 33, so 33-33 = 0 (bad quality)
            # e.g., 'F' is 70, so 70-33 = 37 (good quality)
            score = ord(char) - 33
            
            total_score += score
            total_bases += 1
            
    # Calculate the final average
    if total_bases > 0:
        average_score = total_score / total_bases
        return average_score, len(lines) // 4
    else:
        return 0, 0

# --- Main execution ---
print("Starting FASTQ Quality Control (QC) script...")

avg_quality, num_reads = calculate_average_quality(SAMPLE_FASTQ_DATA)

print(f"--- QC Report ---")
print(f"Total reads processed: {num_reads}")
print(f"Average quality score: {avg_quality:.2f}")

if avg_quality > 30:
    print("Result: This is a HIGH quality file. (Score > 30)")
else:
    print("Result: This is a LOW quality file. (Score <= 30)")

print("\nScript finished.")