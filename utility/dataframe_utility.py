import numpy as np


def df_map(data_frame_1, data_frame_2, index_key, columns_1, columns_2):
    data = []
    if data_frame_1.index.name == index_key:
        # data_frame index
        for key in data_frame_1.index:
            try:
                data.append(data_frame_2.loc[key, columns_2].values)
            except:
                data.append(np.full(len(columns_2), np.nan))
    else:
        for key in data_frame_1.loc[:, index_key]:
            try:
                data.append(data_frame_2.loc[key, columns_2].values)
            except:
                data.append(np.full(len(columns_2), np.nan))
    data_frame_1[columns_1] = data
    return data_frame_1

