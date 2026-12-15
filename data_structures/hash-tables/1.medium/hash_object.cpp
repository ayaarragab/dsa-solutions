#include <bits/stdc++.h>
using namespace std;

int hash_string(string str, int n) {
  long long sum = 0;
  long long nn = n;
  for (int i = 0; i < str.length(); ++i) {
    if (isupper(str[i]))
      sum += ((sum * 26) + (str[i] - 'A')) % nn;
    else if (islower(str[i]))
      sum += ((sum * 26) + (str[i] - 'a')) % nn;
    else if (isdigit(str[i]))
      sum += ((sum * 26) + (str[i] - '0')) % nn;
  }
  return (int)sum;
}

int hash_number(int num, unsigned int n) {
  return (unsigned int)num % n;
}

struct SomeObject {
	const static int INTERNAL_LIMIT = 2147483647;
	string str1, str2;
	int number;

	// Convert all 3 elements as a hash value
	int hash() {
		int sum = 0;
    sum += hash_string(str1, INTERNAL_LIMIT);
    sum += hash_string(str2, INTERNAL_LIMIT);
    sum += hash_number(number, INTERNAL_LIMIT);
    return sum;
	}
};