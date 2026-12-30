R'''
Given a real number between O and 1 (e.g., 0.72) that is passed in as a double, print
the binary representation. If the number cannot be represented accurately in binary with at most 32
characters, print 'ERROR.'
'''


def bin_to_str(n):
    """Return an exact binary fraction in at most 32 characters."""
    if not 0 < n < 1:
        return 'ERROR.'

    result = '0.'
    while n:
        if len(result) == 32:
            return 'ERROR.'
        n *= 2
        bit = int(n)
        result += str(bit)
        n -= bit
    return result


if __name__ == '__main__':
    print(bin_to_str(0.12))
