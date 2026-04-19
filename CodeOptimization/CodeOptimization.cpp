#include <iostream>
#include <vector>
#include <string>
#include <set>
#include <sstream>
#include <map>
using namespace std;

vector<string> split(const string& line) {
    vector<string> tokens;
    stringstream ss(line);
    string word;
    while (ss >> word) tokens.push_back(word);
    return tokens;
}

// Find basic blocks and leaders
pair<vector<vector<string>>, vector<int>>
find_basic_blocks(vector<string>& program) {
    set<int> leaders;
    int n = program.size();

    leaders.insert(0); // first statement

    for (int i = 0; i < n; i++) {
        vector<string> tokens = split(program[i]);
        for (int j = 0; j < tokens.size(); j++) {
            if (tokens[j] == "goto") {
                int target = stoi(tokens.back()) - 1;
                leaders.insert(target);
                if (i + 1 < n) leaders.insert(i + 1);
            }
        }
    }

    vector<int> leader_list(leaders.begin(), leaders.end());
    vector<vector<string>> basic_blocks;

    for (int i = 0; i < leader_list.size(); i++) {
        int start = leader_list[i];
        int end = (i + 1 < leader_list.size()) ? leader_list[i + 1] : n;

        vector<string> block;
        for (int j = start; j < end; j++)
            block.push_back(program[j]);

        basic_blocks.push_back(block);
    }

    return {basic_blocks, leader_list};
}

// Build CFG
map<string, vector<string>>
build_cfg(vector<vector<string>>& blocks, vector<int>& leaders) {
    map<string, vector<string>> cfg;

    for (int i = 0; i < blocks.size(); i++) {
        string name = "B" + to_string(i + 1);
        cfg[name] = {};

        string last = blocks[i].back();
        vector<string> tokens = split(last);

        bool hasGoto = false, isCond = false;

        for (auto& t : tokens) {
            if (t == "goto") hasGoto = true;
            if (t == "if") isCond = true;
        }

        if (hasGoto) {
            int target = stoi(tokens.back()) - 1;

            int targetBlock = -1;
            for (int j = 0; j < leaders.size(); j++) {
                if (leaders[j] == target) targetBlock = j;
            }

            if (targetBlock != -1)
                cfg[name].push_back("B" + to_string(targetBlock + 1));

            if (isCond && i + 1 < blocks.size())
                cfg[name].push_back("B" + to_string(i + 2));
        } else {
            if (i + 1 < blocks.size())
                cfg[name].push_back("B" + to_string(i + 2));
        }
    }

    return cfg;
}

int main() {
    int n;
    cout << "Enter number of statements: ";
    cin >> n;
    cin.ignore();

    vector<string> program;

    cout << "Enter the statements:\n";
    for (int i = 0; i < n; i++) {
        string stmt;
        getline(cin, stmt);
        program.push_back(stmt);
    }

    cout << "\n--- BASIC BLOCKS ---\n";

    auto result = find_basic_blocks(program);
    auto blocks = result.first;
    auto leaders = result.second;

    for (int i = 0; i < blocks.size(); i++) {
        cout << "\nB" << i + 1 << ":\n";
        for (auto& s : blocks[i]) cout << s << endl;
    }

    auto cfg = build_cfg(blocks, leaders);

    cout << "\n--- CFG ---\n";
    for (auto& [b, edges] : cfg) {
        cout << b << " -> ";
        for (auto& e : edges) cout << e << " ";
        cout << endl;
    }

    return 0;
}