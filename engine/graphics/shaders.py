PHYSICS_VERTEX_SHADER = """
    #version 330

    uniform mat4 model;
    uniform mat4 view;
    uniform mat4 projection;

    in vec3 in_position;
    in vec3 in_normal;

    out vec3 frag_normal;
    out vec3 frag_position;

    void main() {
        vec4 world_position = model * vec4(in_position, 1.0);
        frag_position = world_position.xyz;
        mat3 normal_matrix = transpose(inverse(mat3(model)));
        frag_normal = normalize(normal_matrix * in_normal);
        gl_Position = projection * view * world_position;
    }
"""


PHYSICS_FRAGMENT_SHADER = """
    #version 330

    uniform vec3 object_color;
    uniform vec3 light_position;

    in vec3 frag_normal;
    in vec3 frag_position;

    out vec4 out_color;

    void main() {
        vec3 normal = normalize(frag_normal);
        vec3 light_direction = normalize(light_position - frag_position); 
        float diffuse = max(dot(normal, light_direction), 0.0);
        vec3 lighting = object_color * (0.2 + diffuse * 0.8);
        out_color = vec4(lighting, 1.0);
    }
"""


UI_VERTEX_SHADER = """
    #version 330

    in vec2 in_position;

    uniform mat4 projection;
    uniform vec2 position;
    uniform vec2 size;

    void main() {
        vec2 vertex = position + in_position * size;
        gl_Position = projection * vec4(vertex, 0.0, 1.0);
    }
"""


UI_FRAGMENT_SHADER = """
    #version 330
    uniform vec4 bg_color;
    out vec4 out_color;
    void main() {
        out_color = bg_color;
    }
"""
