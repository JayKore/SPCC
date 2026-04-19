#include <iostream>
#include <map>
#include <vector>
#include <sstream>
using namespace std;

// Instruction structure
struct Instruction {
    string mnemonic;
    string reg;
    string operand;
};

// MOT entry
struct MOTEntry {
    string opcode;
    int length;
};

// Machine Opcode Table
map<string, MOTEntry> MOT = {
    {"MOVER", {"04",3}},
    {"ADD", {"01",3}},
    {"SUB", {"02",3}}
};

// Register Table
map<string,string> REG = {
    {"AREG","01"},
    {"BREG","02"},
    {"CREG","03"}
};

// Tables
map<string,int> ST;
map<string,int> LT;
vector<Instruction> ICT;

int start_addr = 0;

// Split function
vector<string> split(string line) {
    vector<string> parts;
    stringstream ss(line);
    string word;
    while(ss >> word)
        parts.push_back(word);
    return parts;
}

// PASS 1
void pass1(vector<string> program) {

    int LC = 0;

    for(string line : program) {

        vector<string> parts = split(line);
        if(parts.empty()) continue;

        string mnemonic = parts[0];

        if(mnemonic == "START") {
            start_addr = stoi(parts[1]);
            LC = start_addr;
        }

        else if(mnemonic == "END") {
            ICT.push_back({"END","",""});
            break;
        }

        else {

            string label = "";
            vector<string> operands;

            // Label detection
            if(MOT.find(mnemonic) == MOT.end()) {
                label = mnemonic;
                mnemonic = parts[1];

                for(int i=2;i<parts.size();i++)
                    operands.push_back(parts[i]);
            }
            else {
                for(int i=1;i<parts.size();i++)
                    operands.push_back(parts[i]);
            }

            if(label != "")
                ST[label] = LC;

            string reg = operands.size() > 0 ? operands[0] : "";
            if(!reg.empty() && reg.back()==',')
                reg.pop_back();

            string operand = operands.size() > 1 ? operands[1] : "";

            // Literal detection
            if(operand.find("='") != string::npos)
                LT[operand] = -1;

            ICT.push_back({mnemonic,reg,operand});
            LC++;
        }
    }

    // Assign addresses to literals
    int lit_addr = LC;
    for(auto &lit : LT) {
        lit.second = lit_addr++;
    }
}

// PASS 2
vector<string> pass2() {

    vector<string> machine_code;
    int LC = start_addr;

    for(auto instr : ICT) {

        if(MOT.find(instr.mnemonic) != MOT.end()) {

            string opcode = MOT[instr.mnemonic].opcode;
            string reg_code = REG[instr.reg];

            int addr = 0;

            if(ST.find(instr.operand) != ST.end())
                addr = ST[instr.operand];

            else if(LT.find(instr.operand) != LT.end())
                addr = LT[instr.operand];

            string line = to_string(LC) + ": " +
                          opcode + " " +
                          reg_code + " " +
                          to_string(addr);

            machine_code.push_back(line);

            LC++;
        }
    }

    return machine_code;
}

// MAIN
int main() {

    vector<string> program;
    string line;

    cout<<"Enter assembly program (type END to finish):\n";

    while(true) {
        getline(cin,line);
        program.push_back(line);

        if(line.find("END")==0)
            break;
    }

    pass1(program);
    vector<string> machine_code = pass2();

    // OUTPUT
    cout<<"\n===== PASS 1 OUTPUT =====\n";

    cout<<"Symbol Table:\n";
    for(auto s:ST)
        cout<<s.first<<" -> "<<s.second<<"\n";

    cout<<"\nLiteral Table:\n";
    for(auto l:LT)
        cout<<l.first<<" -> "<<l.second<<"\n";

    cout<<"\nIntermediate Code:\n";
    for(auto i:ICT)
        cout<<i.mnemonic<<" "<<i.reg<<" "<<i.operand<<"\n";

    cout<<"\n===== PASS 2 OUTPUT =====\n";
    for(auto line:machine_code)
        cout<<line<<"\n";

    return 0;
}