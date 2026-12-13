#include<iostream>
#include <utility>
#include <vector>
using namespace std;

int hash_string(string str, int n) {
  long long sum = 0;
  long long nn = n;
  for (int i = 0; i < str.length(); ++i)
    sum += ((sum * 26) + (str[i] - 'a')) % nn;
  return (int)sum;
}

struct PhoneEntry {
  const static int INTERNAL_LIMIT = 65407;
  string name;
  string phone_number;

  int hash() {
    return hash_string(name, INTERNAL_LIMIT);
  }

  PhoneEntry(string name, string phone_number) : name(name), phone_number(phone_number) {}
	
  void print() {
		cout << "(" << name << ", " << phone_number << ")  ";
	}
};

class PhoneHashTable {
private:
  int table_size;
  vector<vector<PhoneEntry>> table;
public:
  PhoneHashTable(int table_size) : table_size(table_size){
    table.resize(table_size);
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
        table[hash_index] .pop_back();
        return true;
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


int main() {

	PhoneHashTable table(3);
	table.put(PhoneEntry("mostafa", "604-401-120"));
	table.put(PhoneEntry("mostafa", "604-401-777"));	// update
	table.put(PhoneEntry("ali", "604-401-343"));
	table.put(PhoneEntry("ziad", "604-401-17"));
	table.put(PhoneEntry("hany", "604-401-758"));
	table.put(PhoneEntry("belal", "604-401-550"));
	table.put(PhoneEntry("john", "604-401-223"));

	PhoneEntry e("mostafa", "");
	if (table.get(e))
		cout << e.phone_number << "\n";	// 604-401-777

	table.print_all();
	// Hash 0: (ali, 604-401-343)  (hany, 604-401-758)  (john, 604-401-223)
	// Hash 1: (mostafa, 604-401-777)  (ziad, 604-401-17)
	// Hash 2: (belal, 604-401-550)

	cout << table.remove(PhoneEntry("smith", "")) << "\n"; // 0
	cout << table.remove(PhoneEntry("hany", "")) << "\n";  // 1
	cout << table.remove(PhoneEntry("belal", "")) << "\n";  // 1
	table.print_all();
	// Hash 0: (ali, 604-401-343)  (john, 604-401-223)
	// Hash 1: (mostafa, 604-401-777)  (ziad, 604-401-17)


	return 0;
}
