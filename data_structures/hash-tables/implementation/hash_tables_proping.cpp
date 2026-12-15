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
  vector<PhoneEntry*> table;
  PhoneEntry* deleted = new PhoneEntry("", "");
public:
  PhoneHashTable(int table_size) : table_size(table_size){
    table.resize(table_size);
  }

  void put(PhoneEntry* phone) {
    int hash_index = phone->hash() % table_size;
    for (int i = 0; i < table_size; ++i) {
      if (table[hash_index] && table[hash_index]->name == phone->name) {
        table[hash_index] = phone;
        return;
      }
      else if (table[hash_index] && table[hash_index] != deleted) {
        hash_index = ((hash_index + 1) % table_size);
        continue;
      } else {
        table[hash_index] = phone;
        return;
      }
    }
  }

  bool get(PhoneEntry &phone) {
    int hash_index = phone.hash() % table_size;
    for (int i = 0; i < table_size; ++i) {
      if (table[hash_index]) {
        if (table[hash_index]->name == phone.name) {
          phone = *table[hash_index];
          return true;
        } else {
          hash_index = (hash_index + 1) % table_size;
          continue;
        }
      } else
        return false;
    }
    return false;
  }

  bool remove(PhoneEntry phone) {
    int hash_index = phone.hash() % table_size;
    for (int i = 0; i < table_size; ++i) {
      if (table[hash_index]->name == phone.name) {
        delete table[hash_index];
        table[hash_index] = deleted;
        return true;
      }
      hash_index = ((hash_index + 1) % table_size);
    }
    return false;
  }

  void print_all() {
    vector<vector<string>> hashes_sep;
    hashes_sep.resize(table_size);
    for (int i = 0; i < table_size; ++i) {
      if (table[i] && table[i] != deleted) {
        int hash_index = table[i]->hash() % table_size;
        hashes_sep[hash_index].push_back(table[i]->name);
      }
    }
    
    for (int i = 0; i < hashes_sep.size(); ++i) {
      if (!hashes_sep[i].empty()) {
        cout << "Hash [" << i << "]: ";
        for (int j = 0; j < hashes_sep[i].size(); ++j)
          cout << hashes_sep[i][j] << ", ";
        cout << endl;
      }
    }
  }
};


int main() {

	PhoneHashTable table(6);
	table.put(new PhoneEntry("mostafa", "604-401-120"));
	table.put(new PhoneEntry("mostafa", "604-401-777"));	// update
	table.put(new PhoneEntry("ali", "604-401-343"));
	table.put(new PhoneEntry("ziad", "604-401-17"));
	table.put(new PhoneEntry("hany", "604-401-758"));
	table.put(new PhoneEntry("belal", "604-401-550"));
	table.put(new PhoneEntry("john", "604-401-223"));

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
