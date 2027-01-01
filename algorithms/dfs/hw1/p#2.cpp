#include <iostream>
#include <algorithm>
#include <vector>
#include <climits>
using namespace std;

class Employee
{
public:
  int id;
  int importance;
  vector<int> subordinates;
};

void dfs(vector<Employee *> &employees, vector<bool> &visited, int id, int &sum)
{
  sum += employees[id]->importance;
  visited[id] = true;
  for (const Employee *emp : employees)
  {
    if (!visited[emp->id])
      dfs(employees, visited, emp->id, sum);
  }
}
int getImportance(vector<Employee *> employees, int id)
{
  int sum = 0;
  int max_id = INT_MIN;
  
  for(const Employee* e: employees)
    max_id = max_id > e->id ? max_id : e->id;

  vector<bool> visited(max_id + 1);
  
  dfs(employees, visited, id, sum);
  return sum;
}

int main()
{
  Employee *emp1;
  emp1->id = 1;
  emp1->importance = 2;
  emp1->subordinates = {5};

  Employee *emp5;
  emp5->id = 5;
  emp5->importance = -3;
  emp5->subordinates = {};

  vector<Employee *> emps = {emp1, emp5};

  // cout << getImportance(emps, 5) << endl;
}