import shapely.wkt
import geojson
from shapely.geometry import shape

from shapefile import Reader

def shapefile_to_geojson(shapefile_path):
    reader = Reader(shapefile_path)
    features = []

    for feature_record_index, shape_record in enumerate(reader.records()):
        geometry = shape(shapely.wkt.dumps(reader.shape(feature_record_index)[0]))
        properties = {column[0]: value for column, value in zip(reader.field_names, shape_record)}
        features.append({"type": "Feature", "properties": properties, "geometry": geometry})

    return {"type": "FeatureCollection", "name": reader.srs.name, "features": features}

if __name__ == "__main__":
    input_shapefile = "world_countries.shp"
    output_geojson = "world_countries.geojson"

    geojson_data = shapefile_to_geojson(input_shapefile)

    with open(output_geojson, "w") as f:
        f.write(geojson.dumps(geojson_data))