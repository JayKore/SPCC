#include <iostream>
#include <vector>
#include <sstream>
using namespace std;

vector<pair<string,int>> MNT;
vector<string> MDT;
vector<string> PLA;

int main() {

    vector<string> program;
    string line;

    cout << "Enter Macro Program (type END to stop):\n";

    while (true) {
        getline(cin, line);
        program.push_back(line);
        if (line == "END") break;
    }

    bool inMacro = false;

    for (int i = 0; i < program.size(); i++) {

        string line = program[i];
        stringstream ss(line);
        vector<string> parts;
        string word;

        while (ss >> word)
            parts.push_back(word);

        if (parts.empty()) continue;

        if (parts[0] == "MACRO") {
            inMacro = true;
            continue;
        }

        if (inMacro) {

            if (parts[0] == "MEND") {
                MDT.push_back("MEND");
                inMacro = false;
                PLA.clear();
                continue;
            }

            // Macro header
            if (MNT.size() == 0) {

                string macro_name = parts[0];
                MNT.push_back({macro_name, MDT.size()});

                for (int j = 1; j < parts.size(); j++) {
                    PLA.push_back(parts[j]);
                }

                MDT.push_back(line);
            }
            else {
                MDT.push_back(line);
            }
        }
    }

    cout << "\n===== MNT =====\n";
    for (int i = 0; i < MNT.size(); i++)
        cout << i+1 << " " << MNT[i].first << " " << MNT[i].second << endl;

    cout << "\n===== MDT =====\n";
    for (int i = 0; i < MDT.size(); i++)
        cout << i+1 << " " << MDT[i] << endl;

    cout << "\n===== PLA =====\n";
    for (int i = 0; i < PLA.size(); i++)
        cout << i+1 << " " << PLA[i] << endl;

    return 0;
}