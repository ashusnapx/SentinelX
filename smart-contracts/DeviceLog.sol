// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract DeviceLog {
    
    struct LogEntry {
        string deviceId;
        string dataHash;
        uint256 timestamp;
    }

    mapping(string => LogEntry[]) public deviceLogs;
    event DataLogged(string indexed deviceId, string dataHash, uint256 timestamp);

    function logData(string memory deviceId, string memory dataHash) public {
        LogEntry memory newEntry = LogEntry({
            deviceId: deviceId,
            dataHash: dataHash,
            timestamp: block.timestamp
        });

        deviceLogs[deviceId].push(newEntry);
        emit DataLogged(deviceId, dataHash, block.timestamp);
    }

    function getLogCount(string memory deviceId) public view returns (uint256) {
        return deviceLogs[deviceId].length;
    }
}
