def detect_reordering(seq_numbers):

    reorder_count = 0

    for i in range(1, len(seq_numbers)):

        if seq_numbers[i] < seq_numbers[i - 1]:
            reorder_count += 1

    return reorder_count