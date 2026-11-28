#include <cymcp/mcp.hpp>
#include <iostream>

// Integration driver: exercise the SDK client/probe against the application's actual listener.
int main() {
    using namespace cymcp;
    try {
        std::string line;
        std::getline(std::cin, line);
        const auto input = parse_json(line);
        const auto url = input.at("url").get<std::string>();
        if (input.value("command", std::string("probe")) == "probe") {
            const auto info = probe_local_mcp(url, {}, std::chrono::milliseconds(3000));
            const auto status = info.status == LocalMcpStatus::active ? "active" :
                info.status == LocalMcpStatus::authentication_required ? "authentication_required" : "unverified";
            std::cout << Json{{"status", status}, {"advertised", info.advertised},
                {"name", info.name}, {"version", info.version}, {"protocol", info.protocol}}.dump() << '\n';
        } else {
            McpClient client(url, input.value("token", std::string()));
            client.connect();
            std::cout << client.call_tool(input.at("name"), input.at("arguments")).dump() << '\n';
        }
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
