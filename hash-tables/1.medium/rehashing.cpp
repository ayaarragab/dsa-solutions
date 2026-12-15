#include<iostream>
#include<vector>
#include<cmath>
#include<cassert>
#include<sstream>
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

struct PhoneEntry {
  const static int INTERNAL_LIMIT = 65407;
  string name;
  string phone_number;
  int hash() { return hash_string(name, INTERNAL_LIMIT); }

  PhoneEntry(string name, string phone_number)
      : name(name), phone_number(phone_number) {}

  void print() { cout << "(" << name << ", " << phone_number << ")  "; }
};

class PhoneHashTable {
private:
  static constexpr float LF_LIMIT = 0.75;
  int table_size { 10 };
  vector<vector<PhoneEntry>> table;
  int num_of_items{};
  float _calculate_LF() { return float(num_of_items) / table_size; }

public:
  PhoneHashTable(int table_size = 10)
      : table_size(table_size) {
    table.resize(table_size);
  }

  void rehash() {
    int new_size = ceil(num_of_items / LF_LIMIT);
    vector<vector<PhoneEntry>> new_table;
    new_table.resize(new_size);

    for (int i = 0; i < table_size; ++i) {
      if (!table[i].empty()) {
        for (int j = 0; j < table[i].size(); ++j) {
          int new_hash_index = hash_string(table[i][j].name, new_size) % new_size;
          new_table[new_hash_index].push_back(table[i][j]);
        }
      }
    }
    table = new_table;
    table_size = new_size;
  }

  void put(PhoneEntry phone) {
    int hash_index = phone.hash() % table_size;
    for (int i = 0; i < table[hash_index].size(); ++i) {
      if (table[hash_index][i].name == phone.name) {
        table[hash_index][i] = phone;
        return;
      }
    }
    table[hash_index].push_back(phone);
    ++num_of_items;
    if (_calculate_LF() > LF_LIMIT)
      rehash();
  }

  bool get(PhoneEntry &phone) {
    int hash_index = phone.hash() % table_size;
    for (int i = 0; i < table[hash_index].size(); ++i) {
      if (table[hash_index][i].name == phone.name) {
        phone = table[hash_index][i];
        return true;
      }
    }
    return false;
  }

  bool remove(PhoneEntry phone) {
    int hash_index = phone.hash() % table_size;
    for (int i = 0; i < table[hash_index].size(); ++i) {
      if (phone.name == table[hash_index][i].name) {
        swap(table[hash_index][i], table[hash_index].back());
        table[hash_index].pop_back();
        return true;
       --num_of_items;
      }
    }
    return false;
  }

  void print_all() {
    for (int i = 0; i < table_size; ++i) {
      if (table[i].empty())
        continue;
      cout << "Chain of hash [" << i << "]: ";
      for (int j = 0; j < table[i].size(); ++j)
        cout << table[i][j].name << " ";
      cout << endl;
    }
  }
};

string to_str(int val) {
	ostringstream oss;
	oss << val;
	return oss.str();
}

int main() {

	PhoneHashTable table;
	for (int i = 0; i < 100; ++i) {
		table.put(PhoneEntry(to_str(i), to_str(i * 10)));
	}
  table.print_all();
	return 0;
}
