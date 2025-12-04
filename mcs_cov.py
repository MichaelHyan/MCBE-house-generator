from mcstructure import Block, Structure
class convert():
    def __init__(self):
        self.struct_raw = []
        self.struct = []

    def import_mcs(self,path):
        with open(path, 'rb') as f:
            struct_r = Structure.load(f)
        struct_r = str(struct_r).replace(' ',',').replace('\n',',')
        for i in range(10):
            struct_r = struct_r.replace(',,',',')
        self.struct_raw = eval(struct_r)
        return self.struct_raw
    
    def cnvert_raw(self,dict):
        for i in range(len(self.struct_raw)):
            it = []
            for j in range(len(self.struct_raw[i])):
                jt = []
                for k in range(len(self.struct_raw[i][j])):
                    jt.append(dict[self.struct_raw[i][j][k]])
                it.append(jt)
            self.struct.append(it)
    
    def reconvert_raw(self,dict):
        self.struct_raw = []
        def key_value(dict_obj, value):
            return [k for k, v in dict_obj.items() if v == value]
        for i in range(len(self.struct)):
            it = []
            for j in range(len(self.struct[i])):
                jt = []
                for k in range(len(self.struct[i][j])):
                    jt.append(key_value(dict,self.struct[i][j][k])[0])
                it.append(jt)
            self.struct_raw.append(it)

    def mk_structure(self,path):
        x = len(self.struct_raw)
        y = len(self.struct_raw[0])
        z = len(self.struct_raw[0][0])
        struct = Structure(
            (x, y, z),
            Block('minecraft:air')
        )
        for i in range(len(self.struct_raw)):
            for j in range(len(self.struct_raw[i])):
                for k in range(len(self.struct_raw[i][j])):
                    struct.set_block((i,j,k),Block(f'minecraft:{self.struct_raw[i][j][k]}'))
        with open(path, 'wb') as f:
            struct.dump(f)

    def fix_door(self,d,a):
        for i in self.struct:
            for j in range(len(i)-1):
                for k in range(len(i[j])):
                    if i[j][k] == d:
                        i[j+1][k] = a
#struct = Structure(
#(7, 7, 7),
#Block("minecraft:wool", color = "red")
#)